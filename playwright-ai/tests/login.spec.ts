import {test, expect} from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';




test.describe('Login functionality',()=>{
    let loginpage:LoginPage;
test.beforeEach(async({page})=>{
    loginpage=new LoginPage(page);

    await loginpage.navigatetoLoginPage();

}
);

test('should login with valid credentials',async({page})=>{
await loginpage.login('test@example.com','Password123');

await expect(loginpage.message).toHaveText('Login successful!');

});

test('should reject invalid email',async({page})=>{

    await loginpage.login('wrong@example.com','Password123'); 
    await expect (loginpage.message).toHaveText('Invalid email or password');

})

test('should reject invalid password',async({page})=>{

    await loginpage.login('test@example.com','wrong123');
    await expect (loginpage.message).toHaveText('Invalid email or password');



});





});