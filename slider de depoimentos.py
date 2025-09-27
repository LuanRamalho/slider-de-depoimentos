import tkinter as tk
import itertools

class TestimonialSlider:
    def __init__(self, root):
        self.root = root
        self.root.title("Testimonial Slider")
        self.root.configure(bg="#f4f4f9")

        # Lista de depoimentos
        self.testimonials = [
            ('"This company built our website and it looks amazing! Highly recommend."', "Sarah M."),
            ('"Fantastic SEO services. Our traffic has doubled in just 3 months!"', "John D."),
            ('"Creative designs and great communication throughout the project."', "Emily R.")
        ]
        
        self.current = 0

        # Container principal (card)
        self.slider_frame = tk.Frame(root, bg="white", bd=0, relief="flat")
        self.slider_frame.pack(padx=40, pady=40)

        # Texto do depoimento
        self.text_label = tk.Label(
            self.slider_frame, 
            text=self.testimonials[self.current][0], 
            wraplength=300,
            font=("Arial", 12), 
            bg="white", 
            fg="#333",
            justify="center"
        )
        self.text_label.pack(padx=20, pady=(20, 10))

        # Autor
        self.author_label = tk.Label(
            self.slider_frame, 
            text=self.testimonials[self.current][1], 
            font=("Arial", 10, "bold"), 
            bg="white", 
            fg="#3498db"
        )
        self.author_label.pack(pady=(0, 20))

        # Dots de navegação
        self.dots_frame = tk.Frame(self.slider_frame, bg="white")
        self.dots_frame.pack(pady=10)
        self.dots = []
        for i in range(len(self.testimonials)):
            dot = tk.Label(
                self.dots_frame,
                text="●",
                font=("Arial", 10),
                fg="#ccc",
                cursor="hand2",
                bg="white"
            )
            dot.bind("<Button-1>", lambda e, idx=i: self.show_testimonial(idx))
            dot.pack(side="left", padx=5)
            self.dots.append(dot)

        self.update_dots()

        # Troca automática a cada 4 segundos
        self.root.after(4000, self.next_testimonial)

    def show_testimonial(self, index):
        self.current = index
        self.text_label.config(text=self.testimonials[self.current][0])
        self.author_label.config(text=self.testimonials[self.current][1])
        self.update_dots()

    def next_testimonial(self):
        self.current = (self.current + 1) % len(self.testimonials)
        self.show_testimonial(self.current)
        self.root.after(4000, self.next_testimonial)

    def update_dots(self):
        for i, dot in enumerate(self.dots):
            if i == self.current:
                dot.config(fg="#3498db")
            else:
                dot.config(fg="#ccc")

if __name__ == "__main__":
    root = tk.Tk()
    app = TestimonialSlider(root)
    root.mainloop()
