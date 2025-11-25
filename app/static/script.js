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
    displayResult(result, '/notes/')
}

async function register(formElement) {
    let body = Object.fromEntries(new FormData(formElement))
    let result = await sendQuery('/auth/register', body)
    displayResult(result, async function() {
        await login(formElement)
    })
}

async function logout() {
    const url = '/auth/logout'
    await sendQuery(url, {})
    location.href = '/'
}

async function profileSave(formElement) {
    let body = Object.fromEntries(new FormData(formElement))
    if (body.password === "") {
        delete body.password
    }
    if (body.confirm_password === "") {
        delete body.confirm_password
    }
    let result = await sendQuery('/auth/profile-edit/', body)
    displayResult(result, '/profile/')
}

// Категории

async function categoryDelete(id) {
    if (!confirm("Подтвердите...")) {
        return false
    }
    const url = '/category/delete/' + id
    let result = await sendQuery(url, {}, 'DELETE')
    displayResult(result, true)
}

// Заметки

async function noteDelete(id) {
    if (!confirm("Подтвердите...")) {
        return false
    }
    const url = '/note-delete/' + id
    let result = await sendQuery(url, {}, 'DELETE')
    displayResult(result, true)
}

async function togglePin(id, unpin = false) {
    let body = {id, unpin}
    const url = '/note-pin/'
    let result = await sendQuery(url, body)
    displayResult(result, true)
}

// Общие методы

async function sendQuery(url, body, method='POST') {
    let response
    try {
       response = await fetch(url, {
            method: method,
            body: JSON.stringify(body),
            headers: {
                "Content-Type": "application/json"
            }
        })
    } catch (e) {
        return {'error': true, 'msg': e.toString()}
    }
    if (response.ok) {
        let text = await response.text();
        console.log(text)
        return true
    } else {
        try {
            let json = await response.json()
            json.error = true
            return json
        } catch (e) {
            return {'error': true, 'msg': response.statusText}
        }
    }
}

function displayResult(result, callback) {
    console.log(result)
    if (result.error) {
        if (result.detail) {
            alert(result.detail[0].msg)
        } else {
            alert(result.msg)
        }
    } else if (callback) {
        if (typeof callback === 'function') {
            callback()
        } else if (callback === true) {
            location.reload()
        } else {
            location.href = callback
        }
    }
}