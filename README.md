# Playwright E2E Testing Project

A modern end-to-end testing framework using Playwright with TypeScript.

## Features

- **Cross-browser testing**: Chrome, Firefox, and WebKit
- **Mobile testing**: iPhone 12 and Pixel 5 viewports
- **TypeScript support**: Fully typed test code
- **HTML reporting**: Detailed test reports with screenshots and traces
- **Parallel execution**: Tests run in parallel by default
- **Debug mode**: Built-in debugging tools

## Project Structure

```
.
├── tests/                  # Test files
│   └── example.spec.ts     # Example test file
├── playwright.config.ts    # Playwright configuration
├── package.json            # Project dependencies
├── tsconfig.json           # TypeScript configuration
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Installation

Install dependencies using npm:

```bash
npm install
```

This will install Playwright and all required browsers.

## Running Tests

### Run all tests
```bash
npm test
```

### Run tests in UI mode
```bash
npm run test:ui
```

### Run tests in headed mode (visible browser)
```bash
npm run test:headed
```

### Debug tests
```bash
npm run test:debug
```

### Generate test code
```bash
npm run codegen
```

## Writing Tests

Tests are located in the `tests/` directory and should follow the naming pattern `*.spec.ts`.

Example test structure:

```typescript
import { test, expect } from '@playwright/test';

test('should do something', async ({ page }) => {
  await page.goto('https://example.com');
  await expect(page).toHaveTitle('Example');
});
```

## Configuration

Edit `playwright.config.ts` to:
- Change base URL
- Configure browser options
- Set up web servers
- Customize reporters
- Define test timeout values

## Viewing Reports

After running tests, view the HTML report:

```bash
npx playwright show-report
```

## Troubleshooting

### Browsers not installed
Reinstall browsers:
```bash
npx playwright install
```

### Permission issues on Linux/Mac
```bash
sudo npx playwright install-deps
```

## Documentation

- [Playwright Documentation](https://playwright.dev)
- [Best Practices](https://playwright.dev/docs/best-practices)
- [API Reference](https://playwright.dev/docs/api/class-test)

## License

ISC
