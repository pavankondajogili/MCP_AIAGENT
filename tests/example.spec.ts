import { test, expect } from '@playwright/test';

test.describe('Example Test Suite', () => {
  test.beforeEach(async ({ page }) => {
    // Navigate to the page before each test
    await page.goto('https://example.com');
  });

  test('should have title', async ({ page }) => {
    // Expect a title "to contain" a substring.
    await expect(page).toHaveTitle(/Example Domain/);
  });

  test('should have heading', async ({ page }) => {
    // Locate by role
    const heading = page.locator('h1');
    await expect(heading).toContainText('Example Domain');
  });

  test('should have link', async ({ page }) => {
    // Click the link with text "More information..."
    await page.locator('text=More information').click();

    // The new url should be "http://www.iana.org/domains/example"
    await expect(page).toHaveURL(/.*iana.org.*/);
  });
});

test('should navigate between pages', async ({ page }) => {
  // Go to the starting url.
  await page.goto('https://example.com');

  // Find an element with the text "More information..." and click it.
  await page.click('text=More information');

  // The new url should contain "iana.org"
  await expect(page).toHaveURL(/.*iana.org.*/);
});