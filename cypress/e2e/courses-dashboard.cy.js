describe('Courses Dashboard', () => {
  beforeEach(() => {
    cy.visit('/courses');
  });

  it('should display the user name in the header', () => {
    cy.contains('Welcome back, Dummy!').should('be.visible');
  });

//   it('should display a loading message while fetching courses', () => {
    
//   });

//   it('should display courses once loaded', () => {

//   });

//   it('should navigate to the course when clicking continue', () => {

//   });
});