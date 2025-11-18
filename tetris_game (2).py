<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>俄羅斯方塊</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Microsoft JhengHei', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            color: white;
        }
        
        #game-container {
            background: rgba(0, 0, 0, 0.8);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 50px rgba(0, 0, 0, 0.5);
        }
        
        #menu, #game-screen, #game-over {
            text-align: center;
        }
        
        h1 {
            font-size: 48px;
            margin-bottom: 30px;
            text-shadow: 0 0 20px #fff;
        }
        
        .menu-btn {
            display: block;
            width: 300px;
            margin: 15px auto;
            padding: 15px;
            font-size: 20px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: bold;
            transition: transform 0.2s;
        }
        
        .menu-btn:hover {
            transform: scale(1.05);
        }
        
        #game-area {
            display: flex;
            gap: 30px;
            justify-content: center;
            align-items: flex-start;
        }
        
        canvas {
            border: 3px solid #fff;
            border-radius: 10px;
            box-shadow: 0 0 30px rgba(255, 255, 255, 0.3);
        }
        
        #info-panel {
            background: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
            min-width: 200px;
        }
        
        .info-item {
            margin: 15px 0;
            font-size: 18px;
        }
        
        .info-label {
            color: #ffd700;
            font-weight: bold;
        }
        
        .controls {
            margin-top: 20px;
            font-size: 14px;
            line-height: 1.8;
            color: #ccc;
        }
        
        #high-scores {
            margin-top: 30px;
            background: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
        }
        
        .high-score-item {
            margin: 10px 0;
            font-size: 16px;
        }
        
        .hidden {
            display: none;
        }
        
        #game-over {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: rgba(0, 0, 0, 0.95);
            padding: 50px;
            border-radius: 20px;
            border: 3px solid #ffd700;
        }
        
        #game-over h2 {
            font-size: 36px;
            color: #ff4444;
            margin-bottom: 20px;
        }
        
        .new-record {
            color: #ffd700;
            font-size: 24px;
            margin: 15px 0;
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
    </style>
</head>
<body>
    <div id="game-container">
        <div id="menu">
            <h1>🎮 俄羅斯方塊 🎮</h1>
            <button class="menu-btn" onclick="startGame('簡單')">簡單模式</button>
            <button class="menu-btn" onclick="startGame('中等')">中等模式</button>
            <button class="menu-btn" onclick="startGame('困難')">困難模式</button>
            <button class="menu-btn" onclick="startGame('無限')">無限模式</button>
            
            <div id="high-scores">
                <h3>🏆 歷史最高分 🏆</h3>
                <div class="high-score-item">簡單: <span id="hs-easy">0</span></div>
                <div class="high-score-item">中等: <span id="hs-medium">0</span></div>
                <div class="high-score-item">困難: <span id="hs-hard">0</span></div>
                <div class="high-score-item">無限: <span id="hs-infinite">0</span></div>
            </div>
        </div>
        
        <div id="game-screen" class="hidden">
            <div id="game-area">
                <canvas id="tetris" width="300" height="600"></canvas>
                <div id="info-panel">
                    <div class="info-item">
                        <div class="info-label">分數</div>
                        <div id="score">0</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">消除行數</div>
                        <div id="lines">0</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">難度</div>
                        <div id="difficulty">-</div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">最高分</div>
                        <div id="current-high-score">0</div>
                    </div>
                    <div class="controls">
                        <div class="info-label">操作說明</div>
                        ← → 移動<br>
                        ↓ 加速下落<br>
                        ↑ 旋轉<br>
                        空白鍵 快速下落<br>
                        ESC 返回選單
                    </div>
                </div>
            </div>
        </div>
        
        <div id="game-over" class="hidden">
            <h2>遊戲結束！</h2>
            <div style="font-size: 24px; margin: 20px 0;">
                最終分數: <span id="final-score">0</span>
            </div>
            <div id="new-record-text" class="new-record hidden">🎉 新紀錄！🎉</div>
            <button class="menu-btn" onclick="backToMenu()">返回選單</button>
        </div>
    </div>

    <script>
        const canvas = document.getElementById('tetris');
        const ctx = canvas.getContext('2d');
        const BLOCK_SIZE = 30;
        const ROWS = 20;
        const COLS = 10;
        
        const SHAPES = [
            [[1,1,1,1]], // I
            [[1,1],[1,1]], // O
            [[1,1,1],[0,1,0]], // T
            [[1,1,1],[1,0,0]], // L
            [[1,1,1],[0,0,1]], // J
            [[1,1,0],[0,1,1]], // S
            [[0,1,1],[1,1,0]] // Z
        ];
        
        const COLORS = ['#00ffff', '#ffff00', '#ff00ff', '#ff8800', '#0000ff', '#00ff00', '#ff0000'];
        
        const DIFFICULTY_SPEEDS = {
            '簡單': 800,
            '中等': 500,
            '困難': 300,
            '無限': 500
        };
        
        let grid = [];
        let currentPiece = null;
        let score = 0;
        let lines = 0;
        let difficulty = '';
        let gameOver = false;
        let lastFallTime = 0;
        let fallSpeed = 500;
        let highScores = {
            '簡單': 0,
            '中等': 0,
            '困難': 0,
            '無限': 0
        };
        
        function initGrid() {
            grid = Array(ROWS).fill().map(() => Array(COLS).fill(0));
        }
        
        function loadHighScores() {
            const saved = localStorage.getItem('tetrisHighScores');
            if (saved) {
                highScores = JSON.parse(saved);
            }
            updateHighScoresDisplay();
        }
        
        function saveHighScores() {
            localStorage.setItem('tetrisHighScores', JSON.stringify(highScores));
        }
        
        function updateHighScoresDisplay() {
            document.getElementById('hs-easy').textContent = highScores['簡單'];
            document.getElementById('hs-medium').textContent = highScores['中等'];
            document.getElementById('hs-hard').textContent = highScores['困難'];
            document.getElementById('hs-infinite').textContent = highScores['無限'];
        }
        
        function startGame(diff) {
            difficulty = diff;
            fallSpeed = DIFFICULTY_SPEEDS[diff];
            score = 0;
            lines = 0;
            gameOver = false;
            lastFallTime = Date.now();
            
            initGrid();
            spawnPiece();
            
            document.getElementById('menu').classList.add('hidden');
            document.getElementById('game-screen').classList.remove('hidden');
            document.getElementById('game-over').classList.add('hidden');
            
            updateUI();
            gameLoop();
        }
        
        function backToMenu() {
            document.getElementById('menu').classList.remove('hidden');
            document.getElementById('game-screen').classList.add('hidden');
            document.getElementById('game-over').classList.add('hidden');
        }
        
        function spawnPiece() {
            const shapeIndex = Math.floor(Math.random() * SHAPES.length);
            currentPiece = {
                shape: SHAPES[shapeIndex].map(row => [...row]),
                color: COLORS[shapeIndex],
                x: Math.floor(COLS / 2) - 1,
                y: 0
            };
            
            if (checkCollision()) {
                endGame();
            }
        }
        
        function checkCollision(offsetX = 0, offsetY = 0, shape = currentPiece.shape) {
            for (let y = 0; y < shape.length; y++) {
                for (let x = 0; x < shape[y].length; x++) {
                    if (shape[y][x]) {
                        const newX = currentPiece.x + x + offsetX;
                        const newY = currentPiece.y + y + offsetY;
                        
                        if (newX < 0 || newX >= COLS || newY >= ROWS) {
                            return true;
                        }
                        
                        if (newY >= 0 && grid[newY][newX]) {
                            return true;
                        }
                    }
                }
            }
            return false;
        }
        
        function mergePiece() {
            for (let y = 0; y < currentPiece.shape.length; y++) {
                for (let x = 0; x < currentPiece.shape[y].length; x++) {
                    if (currentPiece.shape[y][x]) {
                        const gridY = currentPiece.y + y;
                        const gridX = currentPiece.x + x;
                        if (gridY >= 0) {
                            grid[gridY][gridX] = currentPiece.color;
                        }
                    }
                }
            }
        }
        
        function clearLines() {
            let cleared = 0;
            
            for (let y = ROWS - 1; y >= 0; y--) {
                if (grid[y].every(cell => cell !== 0)) {
                    grid.splice(y, 1);
                    grid.unshift(Array(COLS).fill(0));
                    cleared++;
                    y++;
                }
            }
            
            lines += cleared;
            
            if (cleared === 1) score += 100;
            else if (cleared === 2) score += 300;
            else if (cleared === 3) score += 500;
            else if (cleared === 4) score += 800;
            
            updateUI();
        }
        
        function movePiece(dx, dy) {
            if (!checkCollision(dx, dy)) {
                currentPiece.x += dx;
                currentPiece.y += dy;
                return true;
            }
            return false;
        }
        
        function rotatePiece() {
            const rotated = currentPiece.shape[0].map((_, i) =>
                currentPiece.shape.map(row => row[i]).reverse()
            );
            
            if (!checkCollision(0, 0, rotated)) {
                currentPiece.shape = rotated;
            }
        }
        
        function hardDrop() {
            while (movePiece(0, 1)) {
                score += 2;
            }
            updateUI();
        }
        
        function draw() {
            ctx.fillStyle = '#000';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            
            // 繪製網格
            for (let y = 0; y < ROWS; y++) {
                for (let x = 0; x < COLS; x++) {
                    if (grid[y][x]) {
                        ctx.fillStyle = grid[y][x];
                        ctx.fillRect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE - 1, BLOCK_SIZE - 1);
                    }
                }
            }
            
            // 繪製當前方塊
            if (currentPiece) {
                ctx.fillStyle = currentPiece.color;
                for (let y = 0; y < currentPiece.shape.length; y++) {
                    for (let x = 0; x < currentPiece.shape[y].length; x++) {
                        if (currentPiece.shape[y][x]) {
                            ctx.fillRect(
                                (currentPiece.x + x) * BLOCK_SIZE,
                                (currentPiece.y + y) * BLOCK_SIZE,
                                BLOCK_SIZE - 1,
                                BLOCK_SIZE - 1
                            );
                        }
                    }
                }
            }
            
            // 繪製網格線
            ctx.strokeStyle = '#333';
            for (let i = 0; i <= ROWS; i++) {
                ctx.beginPath();
                ctx.moveTo(0, i * BLOCK_SIZE);
                ctx.lineTo(COLS * BLOCK_SIZE, i * BLOCK_SIZE);
                ctx.stroke();
            }
            for (let i = 0; i <= COLS; i++) {
                ctx.beginPath();
                ctx.moveTo(i * BLOCK_SIZE, 0);
                ctx.lineTo(i * BLOCK_SIZE, ROWS * BLOCK_SIZE);
                ctx.stroke();
            }
        }
        
        function updateUI() {
            document.getElementById('score').textContent = score;
            document.getElementById('lines').textContent = lines;
            document.getElementById('difficulty').textContent = difficulty;
            document.getElementById('current-high-score').textContent = highScores[difficulty];
        }
        
        function endGame() {
            gameOver = true;
            document.getElementById('final-score').textContent = score;
            
            if (score > highScores[difficulty]) {
                highScores[difficulty] = score;
                saveHighScores();
                updateHighScoresDisplay();
                document.getElementById('new-record-text').classList.remove('hidden');
            } else {
                document.getElementById('new-record-text').classList.add('hidden');
            }
            
            document.getElementById('game-over').classList.remove('hidden');
        }
        
        function gameLoop() {
            if (gameOver) return;
            
            const now = Date.now();
            if (now - lastFallTime > fallSpeed) {
                lastFallTime = now;
                
                if (!movePiece(0, 1)) {
                    mergePiece();
                    clearLines();
                    spawnPiece();
                }
            }
            
            draw();
            requestAnimationFrame(gameLoop);
        }
        
        document.addEventListener('keydown', (e) => {
            if (gameOver || document.getElementById('game-screen').classList.contains('hidden')) return;
            
            switch(e.key) {
                case 'ArrowLeft':
                    movePiece(-1, 0);
                    break;
                case 'ArrowRight':
                    movePiece(1, 0);
                    break;
                case 'ArrowDown':
                    if (movePiece(0, 1)) {
                        score += 1;
                        updateUI();
                    }
                    break;
                case 'ArrowUp':
                    rotatePiece();
                    break;
                case ' ':
                    e.preventDefault();
                    hardDrop();
                    break;
                case 'Escape':
                    backToMenu();
                    break;
            }
            
            draw();
        });
        
        loadHighScores();
    </script>
</body>
</html>