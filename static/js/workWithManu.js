function Main(){
    function getManu(){
        fetch("/manu/value")
            .then(response => response.json())
            .then(data => {
                const manuList = data.manu;
                return manuList;
            })
            .then(manuList => {
                console.log(manuList)
                const tableManuZ = document.getElementById('menuTableZ')
                const tableManuO = document.getElementById('menuTableO')
                const arrayWithIDday = ["monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                const arrayWithTrans = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
                for (let i = 0; i < arrayWithIDday.length; i++){
                    newtr = document.createElement("tr")
                    newtr.id = arrayWithIDday[i]
                    flag = false
                    for (let j = 0; j < manuList.length; j++){
                        if (arrayWithTrans[i] == manuList[j][0] && manuList[j][1] == "завтрак"){
                            flag = true
                            for (let y = 0; y < manuList[j].length; y++){
                                if (y != 1){
                                    newth = document.createElement("th")
                                    newth.textContent = manuList[j][y]
                                    newtr.appendChild(newth)
                                }
                            }
                        }
                        if (flag){
                            break
                        }
                    }
                    if (flag){
                        tableManuZ.appendChild(newtr)
                    }
                }
                for (let i = 0; i < arrayWithIDday.length; i++){
                    newtr = document.createElement("tr")
                    newtr.id = arrayWithIDday[i]
                    flag = false
                    for (let j = 0; j < manuList.length; j++){
                        if (arrayWithTrans[i] == manuList[j][0] && manuList[j][1] == "обед"){
                            flag = true
                            for (let y = 0; y < manuList[j].length; y++){
                                if (y != 1){
                                    newth = document.createElement("th")
                                    newth.textContent = manuList[j][y]
                                    newtr.appendChild(newth)
                                }
                            }
                        }
                        if (flag){
                            break
                        }
                    }
                    if (flag){
                        tableManuO.appendChild(newtr)
                    }
                }
            })
            .catch(error => console.error(error));
    }
    getManu()
}

window.onload = Main;