# 📝 To-Do List App (Flask + SQLite)

A simple **web-based** To-Do List application built using **Python Flask**.  
The app allows users to **add**, **edit**, **delete**, **mark tasks as done**, and **view all tasks**, with data stored in a **SQLite database**.

---

## 📌 Features
- Add a new task with title, description, and due date.
- Edit existing tasks.
- Delete tasks by ID.
- Mark tasks as completed.
- View all tasks (pending & completed) via a web interface.

---

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Framework:** Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS (Basic styling)
- **IDE:** Visual Studio Code
- **UML Diagrams:** PlantUML

---

## 📂 Project Structure

```
ToDoListApp/
│── Program.cs          # Main application logic
│── Task.cs             # Task class with properties & methods
│── bin/                # Compiled binaries
│── obj/                # Build files
│── ProjectReport.md    # Project documentation
│── README.md           # Project overview
```

---

## ▶️ How to Run
1. **Clone the repository**  
   ```bash
   git clone https://github.com/YourUsername/ToDoListApp.git
   cd ToDoListApp
   ```

2. **Open the project in Visual Studio Code and browser**  
   ```bash 
   http://127.0.0.1:5000
   code .
    "you will find the code in agile proj file "
   ```

3. **Run the application**  
   ```bash
  python app.py
  ```
4. **Install dependencies**  
```bash
pip install -r requirements.txt
```
---

## 📊 UML Diagrams

### 1️⃣ Class Diagram
```plantuml
@startuml
class Task {
  - int Id
  - string Title
  - string Description
  - DateTime DueDate
  - bool IsCompleted
  + MarkAsCompleted()
  + EditTask()
}

class Program {
  - List<Task> tasks
  + AddTask()
  + EditTask()
  + DeleteTask()
  + MarkTaskAsCompleted()
  + ViewTasks()
}

Program "1" --> "*" Task
@enduml
```

### 2️⃣ Use Case Diagram
```plantuml
@startuml
actor User
rectangle "To-Do List App" {
  User --> (Add Task)
  User --> (Edit Task)
  User --> (Delete Task)
  User --> (Mark Task as Completed)
  User --> (View Tasks)
}
@enduml
```
### 3 activity diagram

```plantuml
@startuml
start
:Add Task;
:Save Task to Database;
:Display in List;
if (User Marks as Done?) then (yes)
  :Update Status;
  :Display as Completed;
else (no)
  :Leave as Pending;
endif
stop
@enduml
```

### 4 sequance diagram

```plantuml
@startuml
actor User
participant "UI" as UI
participant "TaskManager" as TM
participant "Database" as DB

User -> UI: Enter Task Details
UI -> TM: addTask(task)
TM -> DB: Save Task
DB --> TM: Success
TM --> UI: Task Added
UI --> User: Show Confirmation
@enduml

```
---

## 👤 Authors
- **ENG:MOHAMED ELSHAZLY**  
- **ENG:OSAMA ABDELHAKIM**
- Email:moh020558@gmail.com
- GitHub: [shazly716](https://github.com/shazly716)

---
