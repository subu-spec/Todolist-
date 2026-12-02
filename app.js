const form = document.querySelector(".todo-form");
const input = document.querySelector(".todo-input");
const timeInput = document.querySelector(".todo-time");
const taskList = document.querySelector(".todo-list");

form.addEventListener("submit", (event) => {
    event.preventDefault();

    const formData = new FormData(form);
    const task = String(formData.get("task") || "").trim();
    const dueTimeValue = String(formData.get("dueTime") || "");

    if (!task) {
        input.focus();
        return;
    }

    const listItem = document.createElement("li");
    const taskText = document.createElement("span");
    taskText.className = "todo-task";
    taskText.textContent = task;
    listItem.append(taskText);

    if (dueTimeValue) {
        const [hours, minutes] = dueTimeValue.split(":").map(Number);
        const dueTime = new Date(2000, 0, 1, hours, minutes);
        const timeLabel = dueTime.toLocaleTimeString([], {
            hour: "numeric",
            minute: "2-digit"
        });
        const timeElement = document.createElement("time");
        timeElement.className = "todo-due-time";
        timeElement.dateTime = dueTimeValue;
        timeElement.textContent = timeLabel;
        listItem.append(timeElement);
    }

    taskList.append(listItem);

    input.value = "";
    timeInput.value = "";
    input.focus();
});
