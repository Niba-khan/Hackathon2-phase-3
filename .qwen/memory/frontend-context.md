# Agent Context for Frontend Development

## Project Overview
- Building a Next.js 16+ frontend for the Phase II Todo Full-Stack Web Application
- Using App Router architecture
- Integrating with Better Auth for authentication
- Securing API communications with JWT tokens
- Following responsive design principles for mobile, tablet, and desktop

## Tech Stack
- Next.js 16+ with App Router
- React 19+
- TypeScript 5.0+
- Tailwind CSS for styling
- Better Auth for authentication
- SWR or React Query for data fetching and state management

## Key Requirements
- Follow sp.constitution.md strictly
- Implement protected routes that redirect unauthenticated users
- Automatically attach JWT tokens to all authenticated API requests
- Create reusable UI components (Button, Input, Modal)
- Implement responsive design for all screen sizes
- Follow accessibility standards (WCAG 2.1 AA)

## API Integration
- Use the API contracts defined in specs/001-frontend-ui/contracts/
- Implement centralized API client in lib/api.ts
- Handle loading, error, and empty states gracefully
- Ensure all API calls include proper JWT authentication

## Component Structure
- Organize components by feature (auth, tasks, layout)
- Create base UI components in components/ui/
- Use consistent styling with Tailwind CSS
- Implement proper TypeScript interfaces for props

## Environment
- Use NEXT_PUBLIC_API_URL environment variable for API endpoint
- Store JWT tokens in browser storage as appropriate
- Implement proper error boundaries and error handling