# AI Development Instructions

This document provides specific instructions for AI assistants (like Cursor) working on this project.

## Project Context
This is a video scraping application that allows users to scrape and download videos from various sources using YouTube downloader (yt-dlp) or similar tools.

## Code Generation Guidelines

### Backend (Python)
1. **Use type hints** for all function parameters and return types
2. **Add docstrings** to all functions, classes, and modules
3. **Follow PEP 8** style guidelines
4. **Use async/await** for I/O operations when using FastAPI
5. **Validate inputs** using Pydantic models
6. **Handle errors** gracefully with appropriate exceptions
7. **Log important events** using Python's logging module

### Frontend (React/TypeScript)
1. **Use functional components** with hooks
2. **Type all props** and state variables
3. **Use TypeScript** strictly (no `any` types)
4. **Follow React best practices** (keys, memoization when needed)
5. **Handle loading and error states** in all API calls
6. **Use environment variables** for configuration
7. **Keep components small and focused**

## Common Patterns

### API Endpoints
- Always return consistent JSON structure: `{"success": bool, "data": {...}, "error": {...}}`
- Use appropriate HTTP status codes
- Validate all inputs
- Handle errors with try/except blocks

### Error Handling
```python
# Backend example
try:
    result = process_video(url)
    return {"success": True, "data": result}
except Exception as e:
    logger.error(f"Error processing video: {e}")
    return {"success": False, "error": {"message": str(e)}}
```

### React Component Pattern
```typescript
// Frontend example
const Component: React.FC<Props> = ({ prop1, prop2 }) => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  
  // Component logic
  
  return (
    // JSX
  );
};
```

## Testing Requirements
- Write unit tests for all business logic
- Test API endpoints with various inputs
- Test React components with user interactions
- Aim for >80% code coverage

## Security Considerations
- Never expose API keys or secrets in code
- Validate and sanitize all user inputs
- Use environment variables for sensitive data
- Implement rate limiting for API endpoints
- Validate video URLs before processing

## Performance
- Use async operations for I/O
- Implement caching where appropriate
- Optimize React renders with memo/useMemo
- Use pagination for large data sets

## When Adding New Features
1. Update relevant documentation
2. Add unit tests
3. Update API documentation if adding endpoints
4. Consider backward compatibility
5. Update this file if patterns change
