import streamlit as st
import pandas as pd
import os
from pathlib import Path

DATA_PATH = Path("faculty_data.csv")
PHOTOS_DIR = Path("photos")
PHOTOS_DIR.mkdir(exist_ok=True)

DEFAULT_COLUMNS = [
    "id",
    "name",
    "department",
    "designation",
    "email",
    "phone",
    "photo",
]


def load_data() -> pd.DataFrame:
    if DATA_PATH.exists():
        try:
            df = pd.read_csv(DATA_PATH)
        except Exception:
            df = pd.DataFrame(columns=DEFAULT_COLUMNS)
    else:
        df = pd.DataFrame(columns=DEFAULT_COLUMNS)
    return df


def save_data(df: pd.DataFrame) -> None:
    df.to_csv(DATA_PATH, index=False)


def add_faculty(df: pd.DataFrame, row: dict) -> pd.DataFrame:
    if df.empty:
        next_id = 1
    else:
        next_id = int(df["id"].max()) + 1
    row["id"] = next_id
    df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    save_data(df)
    return df


def delete_faculty(df: pd.DataFrame, ids: list) -> pd.DataFrame:
    if not ids:
        return df
    df = df[~df["id"].isin(ids)].copy()
    save_data(df)
    return df


def main():
    st.set_page_config(page_title="Faculty Directory", layout="wide")
    st.title("Faculty Information Portal")

    df = load_data()

    with st.sidebar.form("add_form"):
        st.header("Add New Faculty")
        name = st.text_input("Full name")
        department = st.text_input("Department")
        designation = st.text_input("Designation")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        photo_file = st.file_uploader("Photo (optional)", type=["png", "jpg", "jpeg"], accept_multiple_files=False)
        submitted = st.form_submit_button("Add faculty")

        if submitted:
            if not name:
                st.warning("Please enter a name.")
            else:
                photo_path = ""
                if photo_file is not None:
                    # save the uploaded photo to photos/<id>_<filename>
                    # we don't know the id until we insert, so temporarily save with a uuid-like name
                    tmp_name = f"tmp_{photo_file.name}"
                    photo_path = str(PHOTOS_DIR / tmp_name)
                    with open(photo_path, "wb") as f:
                        f.write(photo_file.getbuffer())

                new_row = {
                    "name": name,
                    "department": department,
                    "designation": designation,
                    "email": email,
                    "phone": phone,
                    "photo": photo_path,
                }
                df = add_faculty(df, new_row)
                # rename photo file to include id
                if new_row["photo"]:
                    new_id = int(df["id"].max())
                    new_photo_name = f"{new_id}_{Path(new_row['photo']).name.replace('tmp_', '')}"
                    final_path = PHOTOS_DIR / new_photo_name
                    try:
                        Path(new_row["photo"]).replace(final_path)
                        df.loc[df["id"] == new_id, "photo"] = str(final_path)
                        save_data(df)
                    except Exception:
                        # if rename fails, leave the path as-is
                        pass
                st.success("Faculty added")

    st.header("Faculty Directory")

    if df.empty:
        st.info("No faculty records yet. Use the sidebar form to add one.")
    else:
        # Show a table and allow simple actions
        st.dataframe(df[DEFAULT_COLUMNS], use_container_width=True)

        st.markdown("---")
        st.subheader("Manage records")
        ids = st.multiselect("Select IDs to delete", options=list(df["id"]))
        if st.button("Delete selected"):
            if ids:
                df = delete_faculty(df, ids)
                st.success(f"Deleted {len(ids)} record(s)")
            else:
                st.warning("No IDs selected")

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download CSV", data=csv, file_name="faculty_data.csv", mime="text/csv")

        st.markdown("---")
        st.subheader("Preview photos")
        cols = st.columns(3)
        for i, (_, row) in enumerate(df.iterrows()):
            with cols[i % 3]:
                st.write(f"{row['id']}: {row['name']}")
                photo = row.get("photo", "")
                if pd.notna(photo) and photo:
                    try:
                        st.image(photo, use_column_width=True)
                    except Exception:
                        st.write("[photo not available]")
                else:
                    st.write("(no photo)")


if __name__ == "__main__":
    main()
