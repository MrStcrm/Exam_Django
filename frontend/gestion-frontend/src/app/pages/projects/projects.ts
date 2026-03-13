import { Component,OnInit } from '@angular/core'
import { CommonModule } from '@angular/common'
import { FormsModule } from '@angular/forms'
import { ApiService } from '../../services/api'
import {RouterLink} from '@angular/router';

@Component({
    standalone:true,
    imports: [CommonModule, FormsModule, RouterLink],
    templateUrl:'./projects.html'
})
export class ProjectsComponent implements OnInit{

      projects:any[]=[]

      name=""
      description=""

      constructor(private api:ApiService){}

      ngOnInit(){
          this.load()
          }

          load(){
          this.api.getProjects().subscribe((res:any)=>{
          this.projects=res
          })
      }

      create(){

          this.api.createProject({
          name:this.name,
          description:this.description
          }).subscribe(()=>{
          this.load()
          })

      }

}
