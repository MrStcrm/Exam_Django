import { Component,OnInit } from '@angular/core'
import { CommonModule } from '@angular/common'
import { FormsModule } from '@angular/forms'
import { ApiService } from '../../services/api'

@Component({
    selector:'app-profile',
    standalone:true,
    imports:[CommonModule,FormsModule],
    templateUrl:'./profile.html'
})

export class ProfileComponent implements OnInit{

      user:any={}

      constructor(private api:ApiService){}

      ngOnInit(){

      this.api.getProfile().subscribe(res=>{
      this.user=res
      })

      }

      update(){

      this.api.updateProfile(this.user).subscribe(()=>{
      alert("Profil modifié")
      })

   }

}
