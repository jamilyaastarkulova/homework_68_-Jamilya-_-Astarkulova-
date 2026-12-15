function makeRequest(url, onload, method) {
    let xhr = new XMLHttpRequest();
    xhr.onload = onload;
    xhr.open(method || 'GET', url);
    xhr.send();
}

function OnClick(event) {
    event.preventDefault();
    console.log('Button clicked');
    let a = event.target;
    const count = document.getElementById(a.dataset.countId);
    let url = a.href;
    console.log(url);

    makeRequest(url, (reqEvent) => {
        const xhr = reqEvent.target;
        console.log('Request completed');
        console.log(xhr.status);
        console.log(xhr.response);
        if (xhr.status === 403) {
            console.log('Forbidden: login required');
            return;
        }
        const data = JSON.parse(xhr.response);
        a.textContent = data.liked ? 'Анлайк' : 'Лайк';
        if (count) {
            count.textContent = data.count;
        }
    });
}

window.addEventListener('load',() => {
    const buttons = document.querySelectorAll('.button_press');
        buttons.forEach(button => {
           button.addEventListener('click', OnClick);

        });
    });