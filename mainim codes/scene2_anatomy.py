from manim import *

class Scene2_Anatomy(Scene):
    def construct(self):
        # 1. Title
        title = Title("Anatomy of a Black Hole")
        self.play(Write(title))

        # 2. Create the components
        singularity = Dot(point=ORIGIN, radius=0.05, color=WHITE)
        event_horizon = Circle(radius=3, color=RED, fill_opacity=0.2)
        event_horizon.set_fill(color=BLACK, opacity=1)
        
        # 3. Animate them appearing
        self.play(GrowFromCenter(event_horizon), run_time=1)
        self.play(Create(singularity))
        self.wait(1)

        # 4. Label the Singularity
        sing_label_text = Text("Singularity", font_size=35).shift(UP*1.5)
        sing_arrow = Arrow(
            sing_label_text.get_bottom(), 
            singularity.get_center(), 
            buff=0.2,
            color=WHITE
        )
        sing_desc = Text("A point of infinite density", font_size=30).next_to(sing_label_text, DOWN)
        
        self.play(Create(sing_arrow), Write(sing_label_text))
        self.play(Write(sing_desc))
        self.wait(1)

        # 5. Label the Event Horizon
        eh_label_text = Text("Event Horizon", font_size=35).shift(DOWN*4)
        eh_arrow = Arrow(
            eh_label_text.get_top(), 
            event_horizon.point_at_angle(270*DEGREES), 
            buff=0.2,
            color=RED
        )
        eh_desc = Text("The 'point of no return'", font_size=30).next_to(eh_label_text, DOWN)
        
        self.play(Create(eh_arrow), Write(eh_label_text))
        self.play(Write(eh_desc))
        self.wait(2)
        
        self.play(FadeOut(sing_desc, eh_desc)) # Clean up
        
        # 6. Show the Schwarzschild Radius
        radius_line = Line(ORIGIN, event_horizon.point_at_angle(0), color=YELLOW)
        radius_label = MathTex("R_s", color=YELLOW).next_to(radius_line, UP, buff=0.1)
        
        self.play(Create(radius_line), Write(radius_label))
        self.wait(1)

        # 7. Show the formula
        formula = MathTex(
            r"R_s = \frac{2GM}{c^2}", 
            font_size=60
        ).to_edge(RIGHT, buff=1)
        
        # Draw a box around the terms
        formula_box = SurroundingRectangle(formula, buff=0.2, color=BLUE)

        self.play(Write(formula), Create(formula_box))
        self.wait(3)
