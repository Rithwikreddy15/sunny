import { CanActivateFn, Router } from '@angular/router';
import { inject } from '@angular/core';

export const authGuard: CanActivateFn = () => {
  if (typeof window === 'undefined') {
    return false;
  }

  const router = inject(Router);
  const rawUser = window.localStorage.getItem('cams_user');

  if (!rawUser) {
    return router.createUrlTree(['/']);
  }

  return true;
};
