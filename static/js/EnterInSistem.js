function Main(){

    async function sendData(data) {
        return await fetch('/', {
            method: 'POST',
            body: data,
        })
    }

    async function handleFormSubmit(event) {
        // Просим форму не отправлять данные самостоятельно
        event.preventDefault()
        const data = new FormData(event.target)
        console.log(Array.from(data.entries()))
        const response = await sendData(data)
        const result = await response.json();
        if (result.message == "Success!"){
            window.location.href = result.nextPage
        }

        console.log(result)
    }

    const applicantForm = document.getElementById('mars-once')
    applicantForm.addEventListener('submit', handleFormSubmit)
}

window.onload = Main;