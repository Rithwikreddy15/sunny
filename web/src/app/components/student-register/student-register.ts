import { Component } from '@angular/core';

import { FormsModule } from '@angular/forms';

import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-register',

  standalone: true,

  imports: [FormsModule],

  templateUrl: './student-register.html',

  styleUrl: './student-register.css'
})

export class StudentRegister {

  studentData = {

    full_name: '',

    email: '',

    phone: '',

    password: '',

    gender: '',

    city: '',

    state: '',

    tenth_marks: '',

    twelfth_marks: ''

  };

  constructor(private studentService: StudentService) {}

  registerStudent() {

    this.studentService
      .registerStudent(this.studentData)
      .subscribe({

        next: (response: any) => {

          console.log(response);

          alert(response.message);

          // RESET FORM
          this.studentData = {

            full_name: '',

            email: '',

            phone: '',

            password: '',

            gender: '',

            city: '',

            state: '',

            tenth_marks: '',

            twelfth_marks: ''

          };

        },

        error: (error) => {

          console.log(error);

          if (error.error.message) {

            alert(error.error.message);

          } else {

            alert('Something went wrong');

          }

        }

      });

  }

}