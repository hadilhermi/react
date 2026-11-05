import bcrypt from 'bcryptjs';

const users = [
  {
    name: 'Admin',
    email: 'admin@licorne.com',
    password: bcrypt.hashSync('123456', 10),
    isAdmin: true,
  },
  {
    name: 'User',
    email: 'user@licorne.com',
    password: bcrypt.hashSync('123456', 10),
    isAdmin: false,
  },
];

export default users;