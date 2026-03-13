import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

@Component({
    selector:'app-tasks',
    standalone:true,
    imports:[CommonModule,FormsModule],
    templateUrl:'./tasks.html'
})

export class TasksComponent implements OnInit{
      tasks:any[]=[];
      projects:any[]=[];
      users:any[]=[];

      title='';
      description='';
      deadline='';
      project='';
      assigned_to='';

      constructor(private api:ApiService){}

      ngOnInit(){

        this.loadTasks();
        this.loadProjects();
        this.loadUsers();

      }

      loadTasks(){

          this.api.getTasks().subscribe({
            next:(res:any)=>{
            this.tasks=res;
           }
        })
      }

      loadProjects(){

          this.api.getProjects().subscribe({

            next:(res:any)=>{
             this.projects=res;
            }
          })
      }

      loadUsers(){

          this.api.getUsers().subscribe({

              next:(res:any)=>{
              this.users=res;
              }
          })
      }

      createTask(){

          const data={

              title:this.title,
              description:this.description,
              deadline:this.deadline,
              project:this.project,
              assigned_to:this.assigned_to
          }

          this.api.createTask(data).subscribe({

                next:()=>{
                this.loadTasks();
                this.title='';
                this.description='';
                this.deadline='';
              }

          })
      }
}
