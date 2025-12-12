const modal = document.getElementById('lifeModal');
const continueBtn = document.getElementById('continue-btn');

const gameContainer = document.getElementById('game-container');
const gameOver = gameContainer.dataset.gameOver === "true";
const resultUrl = gameContainer.dataset.resultUrl;

if (gameOver) {
    modal.style.display = "flex";
}

continueBtn.onclick = () => {
    if (gameOver) {
        window.location.href = resultUrl;
    } else {
        modal.style.display = "none";
    }
};

window.onclick = (e) => {
    if (e.target == modal) {
        modal.style.display = "none";
    }
};

const lifeIcons = document.getElementById("life-icons");

if (lifeIcons) {
    const totalLives = parseInt(lifeIcons.dataset.lives);
    lifeIcons.innerHTML = "";

    for (let i = 0; i < totalLives; i++) {
        lifeIcons.innerHTML += "❤️";
    }
}
