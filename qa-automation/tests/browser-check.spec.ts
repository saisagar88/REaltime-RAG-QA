
import { test, expect } from '@playwright/test';

test('Verify Chromium browser launch', async ({ page }) => {
  await page.goto('https://www.google.com');

  await expect(page).toHaveTitle(/Google/);

  console.log('Chromium browser launched successfully!');
});
