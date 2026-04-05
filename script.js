let count=0;
document.querySelectorAll(".btncart").forEach( btn => {
    btn.addEventListener("click",() => {
        if(btn.innerText==="Add to Cart") {
        count++;
         btn.innerText="added successfully";
        }
    else {
        count--;
        btn.innerText="Add to Cart";
    }
         document.getElementById("cart-count").innerText=count;
        
         
    });
});
const mobileMenu = document.getElementById("mobile-menu");
const navLinks = document.getElementById("nav-links");

mobileMenu.addEventListener("click", () => {
    navLinks.classList.toggle("active");
});
.footerimg {
    background-image:url("images\pexels-jessbaileydesign-755992.jpg");
    
}