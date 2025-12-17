describe('SignIn Page', () => {
  beforeEach(() => {
    cy.visit('/');
  });

  it('should render the EmailLoginForm', () => {
    cy.get('form').should('exist'); 
  });

  it('should validate email input', () => {
    cy.get('#email').type('invalid-email'); 
    cy.get('form').submit();
    cy.get('p').should('contain', 'Please enter a valid email address');
  });

  it('should handle successful login', () => {
    cy.get('#email').type('user@example.com'); 
    cy.get('button[type="submit"]').click(); 
    cy.url().should('include', '/courses'); 
  });

  // it('should display error for not registered users', () => {
  //   cy.get('#email').type('user@example.com'); 
  //   cy.get('button[type="submit"]').click(); 
  // });
});