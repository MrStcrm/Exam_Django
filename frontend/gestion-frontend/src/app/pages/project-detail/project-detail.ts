import { Component,OnInit } from '@angular/core'
import { CommonModule } from '@angular/common'
import { FormsModule } from '@angular/forms'
import { ActivatedRoute } from '@angular/router'
import { ApiService } from '../../services/api'

@Component({
    standalone:true,
    imports:[CommonModule,FormsModule],
    templateUrl:'./project-detail.html'
})
export class ProjectDetailComponent implements OnInit{

      tasks:any[]=[]
      users:any[]=[]

      title=""
      description=""
      deadline=""
      assigned_to=""
      projectId:any

      constructor(private route:ActivatedRoute,private api:ApiService){}

      ngOnInit(){

          this.projectId=this.route.snapshot.paramMap.get("id")

          this.api.getTasks().subscribe((res:any)=>{
          this.tasks=res.filter((t:any)=>t.project==this.projectId)
          })

          this.api.getUsers().subscribe((res:any)=>{
          this.users=res
          })

      }

      createTask() {
        this.api.createTask({
          title:this.title,
          description:this.description,
          deadline:this.deadline,
          project:this.projectId,
          assigned_to:this.assigned_to
        }).subscribe(() => location.reload());
      }
}
