import { Routes } from '@angular/router'

import { LoginComponent } from './pages/login/login'
import { RegisterComponent } from './pages/register/register'
import { DashboardComponent } from './pages/dashboard/dashboard'
import { ProjectsComponent } from './pages/projects/projects'
import { ProjectDetailComponent } from './pages/project-detail/project-detail'
import { ProfileComponent } from './pages/profile/profile'
import { StatsComponent } from './pages/stats/stats'

export const routes:Routes=[

{path:'',component:LoginComponent},
{path:'register',component:RegisterComponent},
{path:'dashboard',component:DashboardComponent},
{path:'projects',component:ProjectsComponent},
{path:'project/:id',component:ProjectDetailComponent},
{path:'profile',component:ProfileComponent},
{path:'stats',component:StatsComponent}

]
