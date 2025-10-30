// Rock Paper Scissors - simple vanilla JS
const choices = ['rock','paper','scissors'];
const winScore = 5;
let playerScore = 0, computerScore = 0;

const playerScoreEl = document.getElementById('player-score');
const computerScoreEl = document.getElementById('computer-score');
const messageEl = document.getElementById('message');
const playerPickEl = document.getElementById('player-pick');
const computerPickEl = document.getElementById('computer-pick');
const choiceButtons = document.querySelectorAll('.choice');
const resetBtn = document.getElementById('reset');

function computerChoice(){
  const i = Math.floor(Math.random()*choices.length);
  return choices[i];
}

function decide(player, computer){
  if(player === computer) return 'tie';
  if(
    (player === 'rock' && computer === 'scissors') ||
    (player === 'paper' && computer === 'rock') ||
    (player === 'scissors' && computer === 'paper')
  ) return 'win';
  return 'lose';
}

function updateUI(player, computer, result){
  playerPickEl.textContent = capitalize(player);
  computerPickEl.textContent = capitalize(computer);
  if(result === 'win'){
    messageEl.textContent = 'You win this round!';
    messageEl.classList.remove('lose');
    messageEl.classList.add('win');
  } else if(result === 'lose'){
    messageEl.textContent = 'You lost this round.';
    messageEl.classList.remove('win');
    messageEl.classList.add('lose');
  } else {
    messageEl.textContent = "It's a tie.";
    messageEl.classList.remove('win','lose');
  }
  playerScoreEl.textContent = playerScore;
  computerScoreEl.textContent = computerScore;
}

function capitalize(s){
  return s.charAt(0).toUpperCase() + s.slice(1);
}

function setGameOver(winner){
  messageEl.textContent = winner === 'player' ? 'You won the game! 🎉' : 'Computer won the game. Try again!';
  choiceButtons.forEach(b => b.classList.add('disabled'));
}

function playRound(player){
  if(playerScore >= winScore || computerScore >= winScore) return;
  const comp = computerChoice();
  const result = decide(player, comp);
  if(result === 'win') playerScore++;
  else if(result === 'lose') computerScore++;
  updateUI(player, comp, result);
  if(playerScore >= winScore) setGameOver('player');
  else if(computerScore >= winScore) setGameOver('computer');
}

choiceButtons.forEach(btn => {
  btn.addEventListener('click', () => {
    const choice = btn.dataset.choice;
    // minor click feedback
    btn.animate([{transform:'scale(1)'},{transform:'scale(0.96)'},{transform:'scale(1)'}],{duration:140});
    playRound(choice);
  });
});

resetBtn.addEventListener('click', () => {
  playerScore = 0; computerScore = 0;
  playerScoreEl.textContent = playerScore;
  computerScoreEl.textContent = computerScore;
  messageEl.textContent = 'Make your move!';
  messageEl.classList.remove('win','lose');
  playerPickEl.textContent = '—';
  computerPickEl.textContent = '—';
  choiceButtons.forEach(b => b.classList.remove('disabled'));
});
