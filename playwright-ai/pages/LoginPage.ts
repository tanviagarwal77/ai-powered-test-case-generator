import {Page,Locator} from '@playwright/test';

export class LoginPage{
readonly page:Page;
readonly emailinput:Locator;
readonly password:Locator;
readonly loginbtn:Locator;
readonly message:Locator;


constructor(page:Page){

this.page=page;
this.emailinput=page.getByLabel('Email');
this.password=page.getByLabel('password');
this.loginbtn=page.getByRole('button',{name:'Login'});
this.message=page.getByRole('status');

}

async navigatetoLoginPage(){

    await this.page.goto('/login.html');
}
async login(email:string,password:string){
  await this.emailinput.fill(email);
  await this.password.fill(password);
  await this.loginbtn.click();




}





}