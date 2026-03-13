import { Injectable } from '@angular/core'
import { HttpClient } from '@angular/common/http'
import { Observable } from 'rxjs'

@Injectable({providedIn:'root'})
export class ApiService{

API="http://127.0.0.1:8000/api/"

constructor(private http:HttpClient){}

login(data:any){
return this.http.post(this.API+"login/",data)
}

register(data:any){
return this.http.post(this.API+"register/",data)
}

getDashboard(){
return this.http.get(this.API+"dashboard/")
}

getProjects(){
return this.http.get(this.API+"projects/")
}

createProject(data:any){
return this.http.post(this.API+"projects/create/",data)
}

deleteProject(id:number){
return this.http.delete(this.API+"projects/delete/"+id+"/")
}

getTasks(){
return this.http.get(this.API+"tasks/")
}

createTask(data:any){
return this.http.post(this.API+"tasks/create/",data)
}

getUsers(){
return this.http.get(this.API+"users/")
}

getProfile(){
return this.http.get(this.API+"profile/")
}

updateProfile(data:any){
return this.http.put(this.API+"profile/update/",data)
}

getStats(){
return this.http.get(this.API+"stats/")
}

 // Méthode pour changer le mot de passe
  changePassword(data: { oldPassword: string; newPassword: string }): Observable<any> {
    return this.http.post(this.API+"password-change", data);
  }

}
