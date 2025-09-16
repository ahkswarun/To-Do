class tasknode:
    def __init__(self,title,priority=0):
        self.title=title
        self.completed=False
        self.priority=priority
        self.next=None
    
class ToDoList:
    def __init__(self):
        self.head=None
        self.undo_stack=[]
        self.redo_stack=[]
    
    def add_task(self,title,priority=0):
        new_node=tasknode(title,priority)
        new_node.next=self.head
        self.head=new_node
        self.undo_stack.append(("add",title))
        self.redo_stack.clear()
    
    def delete_task(self,title):
        prev,curr=None,self.head
        while curr:
            if curr.title==title:
                if prev:
                    prev.next=curr.next
                else:
                    self.head=curr.next
                
                self.undo_stack.append(("delete",curr))
                self.redo_stack.clear()
                return True
            prev,curr=curr,curr.next
        return False
    
    def mark_complete(self,title):
        curr=self.head
        while curr:
            if curr.title==title:
                curr.completed=True
                self.undo_stack.append(("complete",curr))
                self.redo_stack.clear()
                return True
            curr=curr.next
        return False
    
    def view_tasks(self):
        tasks=[]
        curr=self.head
        while curr:
            tasks.append((curr.title,curr.priority,curr.completed))
            curr=curr.next
        
        return sorted(tasks,key=lambda x:x[1], reverse=True)
    
    def search(self,keyword):
        result=[]
        curr=self.head
        while curr:
            if keyword.lower() in curr.title.lower():
                result.append(curr.title)
            curr=curr.next
        return result
    
    def undo(self):
        if not self.undo_stack:
            return "Empty"
        action=self.undo_stack.pop()
        if action[0]=="add":
            self.delete_task(action[1])
            self.redo_stack.append(action)
        elif action[0]=="delete":
            node=action[1]
            node.next=self.head
            self.head=node
            self.redo_stack.append(("delete restore", node))
        elif action[0] =="complete":
            action[1].completed=False
            self.redo_stack.append(action)
    
    def redo(self):
        if not self.redo_stack:
            return "Nothing to redo"
        action=self.redo_stack.pop()
        if action[0]=="add":
            self.add_task(action[1])
        elif action[0]=="delete_restore":
            self.delete_task(action[1].title)
        elif action[0]=="complete":
            action[1].completed=True

todo=ToDoList()
while True:
    print("\nOptions: add | delete | complete | view | search | undo | redo | exit")
    command=input("Enter command: ").strip().lower()
    
    if command=="add":
        title=input("Task titles: ")
        priority=int(input("priority (0-10): "))
        todo.add_task(title,priority)
    
    elif command=="delete":
        title=input("Task title to delete: ")
        if todo.delete_task(title):
            print("Task deleted")
        else:
            print("Task not found")
    
    elif command=="complete":
        title = input("Task title to mark complete: ")
        if todo.mark_complete(title):
           print("Task marked complete.")
        else:
            print("Task not found.") 
    
    elif command=="view":
        print("\n List: ")
        for t in todo.view_tasks():
            status="yes" if t[2] else "No"
            print(f"{t[0]} [priority: {t[1]}]-{status}")
            
    elif command =="search":
        kw=input("Search: ")
        matches=todo.search(kw)
        print("Found: ",matches)
    
    elif command=="undo":
        todo.undo()
        print("Done")
    
    elif command=="redo":
        todo.redo()
        print("Done")
    
    elif command=="exit":
        break
    
    else:
        print("invalid")
    