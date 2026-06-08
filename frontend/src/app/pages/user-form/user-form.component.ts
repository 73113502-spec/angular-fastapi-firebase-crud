import { Component, OnInit, inject, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, Validators } from '@angular/forms';
import { RouterLink, Router, ActivatedRoute } from '@angular/router';
import { finalize } from 'rxjs';
import { UsersService } from '../../services/users.service';

@Component({
  selector: 'app-user-form',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterLink],
  templateUrl: './user-form.component.html',
  styleUrls: ['./user-form.component.css'],
})
export class UserFormComponent implements OnInit {
  private fb = inject(FormBuilder);
  private usersService = inject(UsersService);
  private router = inject(Router);
  private route = inject(ActivatedRoute);
  private cdr = inject(ChangeDetectorRef);

  loading = false;
  errorMessage = '';
  isEditMode = false;
  userId: string | null = null;

  form = this.fb.group({
    name: ['', Validators.required],
    email: ['', [Validators.required, Validators.email]],
  });

  ngOnInit(): void {
    this.userId = this.route.snapshot.paramMap.get('id');
    if (this.userId) {
      this.isEditMode = true;
      this.loadUser();
    }
  }

  loadUser(): void {
    this.loading = true;
    this.cdr.detectChanges();
    this.usersService.getUser(this.userId!).pipe(
      finalize(() => {
        this.loading = false;
        this.cdr.detectChanges();
      })
    ).subscribe({
      next: (user) => {
        this.form.patchValue({ name: user.name, email: user.email });
        this.cdr.detectChanges();
      },
      error: () => {
        this.errorMessage = 'Error al cargar el usuario';
        this.cdr.detectChanges();
      },
    });
  }

  onSubmit(): void {
    if (this.form.invalid) return;

    this.errorMessage = '';
    const data = { name: this.form.value.name!, email: this.form.value.email! };

    if (this.isEditMode) {
      this.usersService.updateUser(this.userId!, data).subscribe({
        next: () => this.router.navigate(['/users']),
        error: () => {
          this.errorMessage = 'Error al actualizar el usuario';
        },
      });
    } else {
      this.usersService.createUser(data).subscribe({
        next: () => this.router.navigate(['/users']),
        error: () => {
          this.errorMessage = 'Error al crear el usuario';
        },
      });
    }
  }
}
