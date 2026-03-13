import { Component,OnInit } from '@angular/core'
import { CommonModule } from '@angular/common'
import { ApiService } from '../../services/api'

@Component({
  standalone:true,
  imports:[CommonModule],
  templateUrl:'./stats.html'
})
export class StatsComponent implements OnInit{
    stats:any[]=[]
      constructor(private api:ApiService){}

      ngOnInit(){

      this.api.getStats().subscribe((res:any)=>{
      this.stats=res
      })
    }
}
