import {test, expect } from '@playwright/test';
test('Playwright homepage should load successfully',async({page})=>{
await page.goto('https://playwright.dev/');
const headings = await page.locator('h1, h2').allTextContents();
const links = await page.getByRole('link').allTextContents();

console.log('Links found:', links);

console.log('Headings found:', headings);
await expect(
   page.getByRole('heading', {
            name: 'Playwright enables reliable web automation for testing, scripting, and AI agents.'
        })
    ).toBeVisible();
await expect(
    page.getByRole('link',{
    name :'Get started'
})
).toBeVisible();






});