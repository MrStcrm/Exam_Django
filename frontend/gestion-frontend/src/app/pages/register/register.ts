import { Component } from '@angular/core'
import { FormsModule } from '@angular/forms'
import { Router } from '@angular/router'
import { ApiService } from '../../services/api'
import { RouterModule } from '@angular/router'

@Component({
    selector:'app-register',
    standalone:true,
    imports:[FormsModule,RouterModule],
    templateUrl:'./register.html'
})

export class RegisterComponent{

username=''
email=''
password=''
role='student'

constructor(private api:ApiService, private router:Router){}

      register(){

          this.api.register({
          username:this.username,
          email:this.email,
          password:this.password,
          role:this.role
          }).subscribe(()=>{
          this.router.navigate(['/login'])
          })
      }

}
