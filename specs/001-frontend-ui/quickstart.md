# Quickstart Guide for Frontend Development

## Prerequisites
- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API (running locally or remotely)

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Navigate to the frontend directory**
   ```bash
   cd frontend
   ```

3. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

4. **Set up environment variables**
   Create a `.env.local` file in the frontend directory with the following:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api
   # Adjust the URL to match your backend API endpoint
   ```

5. **Run the development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

6. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## Key Features

- **Authentication**: Users can sign up, log in, and log out securely
- **Protected Routes**: Unauthenticated users are redirected to login
- **Task Management**: Create, read, update, and delete tasks
- **Responsive Design**: Works on mobile, tablet, and desktop
- **JWT Integration**: Automatic token attachment to API requests

## Common Commands

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run linter
- `npm run test` - Run tests

## Troubleshooting

- If you get authentication errors, ensure your backend is running and the API URL is correct
- If pages don't load, check that you're properly authenticated
- For styling issues, verify Tailwind CSS is properly configured