import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

test.describe('AI Generated Login Tests', () => {

    test("TC001", async ({ page }) => {
        const loginPage = new LoginPage(page);

        await loginPage.navigatetoLoginPage();
        await loginPage.login("test@example.com", "Password123");

        await expect(loginPage.message).toHaveText("Login successful!");
    });

    test("TC002", async ({ page }) => {
        const loginPage = new LoginPage(page);

        await loginPage.navigatetoLoginPage();
        await loginPage.login("wrong@example.com", "Password123");

        await expect(loginPage.message).toHaveText("Invalid email or password");
    });

    test("TC003", async ({ page }) => {
        const loginPage = new LoginPage(page);

        await loginPage.navigatetoLoginPage();
        await loginPage.login("test@example.com", "wrong123");

        await expect(loginPage.message).toHaveText("Invalid email or password");
    });

});
