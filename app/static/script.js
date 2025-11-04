function addNote() {
    const formDataToJson = (formData) => JSON.stringify(Object.fromEntries(formData));
    const formElement = document.querySelector('form');
    const jsonData = formDataToJson(new FormData(formElement));
}

async function noteDelete(id) {
    const url = '/note-delete/' + id
    await sendQuery(url, {}, 'DELETE')
}

async function togglePin(id, unpin = false) {
    let body = {id, unpin}
    const url = '/note-pin/'
    await sendQuery(url, body)
}

async function sendQuery(url, body, method='POST') {
    let response = await fetch(url, {
        method: method,
        body: JSON.stringify(body),
        headers: {
            "Content-Type": "application/json"
        }
    })
    if (response.ok) {
        let text = await response.text();
        location.reload()
        console.log(text)
    } else {
        try {
            await Promise.reject(response)
        } catch (e) {
            console.error(e.status, e.statusText)
        }
    }
}