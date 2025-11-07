function addNote(formElement) {
    formElement.querySelector('[name="content"]').value = quill.getSemanticHTML()
    // const formDataToJson = (formData) => JSON.stringify(Object.fromEntries(formData));
    // const jsonData = formDataToJson(new FormData(formElement));
    formElement.submit()
}

// Авторизация

async function login(formElement) {
    let body = Object.fromEntries(new FormData(formElement))
    let result = await sendQuery('/auth/login', body)
    if (result === true) {
        location.href = '/notes'
    } else {
        alert(result.detail[0].msg)
    }
}

async function register(formElement) {
    let body = Object.fromEntries(new FormData(formElement))
    let result = await sendQuery('/auth/register', body)
    if (result === true) {
        await login(formElement)
        // location.href = '/login'
    } else {
        alert(result.detail)
    }
}

async function logout() {
    const url = '/auth/logout'
    await sendQuery(url, {})
    location.href = '/'
}

// Заметки

async function noteDelete(id) {
    const url = '/note-delete/' + id
    await sendQuery(url, {}, 'DELETE')
    location.reload()
}

async function togglePin(id, unpin = false) {
    let body = {id, unpin}
    const url = '/note-pin/'
    await sendQuery(url, body)
    location.reload()
}

// Общие методы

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
        console.log(text)
        return true
    } else {
        try {
            return await response.json()
            // console.log(json)
            // await Promise.reject(response)
        } catch (e) {
            console.error(e.status, e.statusText)
        }
    }
}