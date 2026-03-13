import { Component } from '@angular/core'
import { FormsModule } from '@angular/forms'
import { Router } from '@angular/router'
import { ApiService } from '../../services/api'

@Component({
    standalone:true,
    imports:[FormsModule],
    templateUrl:'./login.html'
})
export class LoginComponent{

    username=""
    password=""

    constructor(private api:ApiService,private router:Router){}

    login(){

    this.api.login({
      username:this.username,
      password:this.password
    }).subscribe((res:any)=>{

      if(res.success){
        this.router.navigate(['/dashboard'])
      }else{
        alert("Login incorrect")
      }

    })
  }
}
