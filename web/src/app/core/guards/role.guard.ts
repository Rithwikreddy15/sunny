import { CanActivateFn, Router } from '@angular/router';
import { inject } from '@angular/core';

export const roleGuard = (allowedRole: 'student' | 'admin'): CanActivateFn => {
  return () => {
    if (typeof window === 'undefined') {
      return false;
    }

    const router = inject(Router);
    const rawUser = window.localStorage.getItem('cams_user');
    if (!rawUser) {
      return router.createUrlTree(['/']);
    }

    const user = JSON.parse(rawUser);
    if (user.role !== allowedRole) {
      return router.createUrlTree(['/']);
    }

    return true;
  };
};
