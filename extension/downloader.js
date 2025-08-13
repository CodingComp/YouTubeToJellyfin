const jellyfin_ip = "localhost"
const jellyfin_port = "8765"

var websocket;
var websocketHeartbeatInterval;

const btnImg = document.createElement('img');
btnImg.className = "btnImg"
const imageUrl = chrome.runtime.getURL("images/download_btn_icon.png");
btnImg.setAttribute("src", imageUrl);

const downloadBtn = document.createElement('button');
downloadBtn.className = "downloadBtn ytp-button"
downloadBtn.appendChild(btnImg)
downloadBtn.onclick = downloadClicked
downloadBtn.setAttribute("title", "Download To Jellyfin");

var controls = document.getElementsByClassName("ytp-right-controls")[0]
controls.appendChild(downloadBtn)


/* Websocket Functions */


function makeWebsocket() {
    websocket = new WebSocket(`ws://${jellyfin_ip}:${jellyfin_port}`)
    makeListeners()
}

function closeWebsocket() {
    websocket.close()
}

function makeListeners() {
    websocket.onopen = function () {
        console.log("Connected!")
        var videoUrl = document.URL.slice(0, document.URL.indexOf('&'));
        websocket.send(videoUrl)
        closeWebsocket()
    }
}

function downloadClicked() {
  makeWebsocket()
}