import { Component } from '@angular/core';
import {ApiService } from '../../services/api';
import {FormsModule} from '@angular/forms';

@Component({
  selector: 'app-password-change',
  templateUrl: './password-change.html',
  imports: [
    FormsModule
  ],
  styleUrls: ['./password-change.css']
})
export class PasswordChangeComponent {
  oldPassword: string = '';
  newPassword: string = '';

  constructor(private api: ApiService) {}

  changePassword(): void {
    const data = {
      oldPassword: this.oldPassword,
      newPassword: this.newPassword
    };

    this.api.changePassword(data).subscribe({
      next: (res) => {
        console.log('Mot de passe changé !', res);
        alert('Mot de passe changé avec succès !');
      },
      error: (err) => {
        console.error('Erreur lors du changement de mot de passe', err);
        alert('Erreur : impossible de changer le mot de passe.');
      }
    });
  }
}
