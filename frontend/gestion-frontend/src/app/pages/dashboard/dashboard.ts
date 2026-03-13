import { Component, OnInit } from '@angular/core'
import { CommonModule } from '@angular/common'
import { ApiService } from '../../services/api'
import { RouterModule } from '@angular/router'

@Component({
    selector:'app-dashboard',
    standalone:true,
    imports:[CommonModule,RouterModule],
    templateUrl:'./dashboard.html'
})

export class DashboardComponent implements OnInit{

    stats:any

    constructor(private api:ApiService){}

    ngOnInit(){

    this.api.getDashboard().subscribe(res=>{
    this.stats=res
    })

  }
}
