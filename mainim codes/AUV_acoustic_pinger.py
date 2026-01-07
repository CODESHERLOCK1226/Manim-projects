from manim import *

# manim -pql auv_scene.py AcousticLocalizationScene

class AcousticLocalizationScene(Scene):
    def construct(self):
        # 1. Title and Setup
        title = Title("AUV Project: Acoustic Pinger Localization")
        self.add(title)

        # 2. Create the AUV and Pinger
        auv = Rectangle(width=2, height=1, color=BLUE).shift(LEFT * 4)
        auv_label = Tex("AUV", font_size=35).next_to(auv, UP)
        
        # We'll use 2 hydrophones for a clear 2D demo
        h1 = Dot(auv.get_corner(DOWN + LEFT) + RIGHT*0.5, color=YELLOW)
        h1_label = Tex("H1", font_size=30).next_to(h1, DOWN)
        
        h2 = Dot(auv.get_corner(UP + LEFT) + RIGHT*0.5, color=YELLOW)
        h2_label = Tex("H2", font_size=30).next_to(h2, UP)

        pinger = Dot(RIGHT * 5 + DOWN * 2, color=RED, radius=0.15)
        pinger_label = Tex("Acoustic Pinger (Target)", font_size=35).next_to(pinger, UP)

        self.play(Create(auv), Write(auv_label), Create(h1), Create(h2), Write(h1_label), Write(h2_label))
        self.play(Create(pinger), Write(pinger_label))
        self.wait(1)

        # 3. Animate the Sound Wave
        wave = Circle(radius=0.1, color=RED).move_to(pinger)
        
        # === FIX IS HERE ===
        # Calculate distance to H1 and H2 using numpy's norm function
        dist_h1 = np.linalg.norm(h1.get_center() - pinger.get_center())
        dist_h2 = np.linalg.norm(h2.get_center() - pinger.get_center())
        # === END OF FIX ===

        # Animate the wave expanding
        self.play(
            wave.animate.scale_to_fit_width(dist_h1 * 2), 
            run_time=2, 
            rate_func=linear
        )
        self.play(Flash(h1, color=YELLOW, flash_radius=0.3))
        
        # Continue the wave to H2
        self.play(
            wave.animate.scale_to_fit_width(dist_h2 * 2), 
            run_time=0.5, # Shorter time for the difference
            rate_func=linear
        )
        self.play(Flash(h2, color=YELLOW, flash_radius=0.3))
        self.play(FadeOut(wave))
        self.wait(1)

        # 4. Show the Time Difference (Δt)
        dt_text = MathTex(r"\Delta t", font_size=40).next_to(auv, RIGHT, buff=1).shift(UP)
        dt_desc = Tex("= Time difference of wave arrival", font_size=30).next_to(dt_text, RIGHT)
        
        self.play(Write(dt_text), Write(dt_desc))
        self.wait(2)

        # 5. Show the Calculation (from your doc, section 6.6.2)
        # Draw a line 'd' between hydrophones
        d_line = Line(h1.get_center(), h2.get_center(), color=WHITE)
        d_label = MathTex("d", font_size=30).next_to(d_line, LEFT)
        
        # Draw a bearing line
        bearing_line = DashedLine(auv.get_center(), pinger.get_center(), color=GRAY)
        
        # Get angle
        angle = bearing_line.get_angle()
        theta = Angle(Line(auv.get_center(), auv.get_center()+RIGHT), bearing_line, radius=1, other_angle=False)
        theta_label = MathTex(r"\theta", font_size=40).move_to(
            Angle(Line(auv.get_center(), auv.get_center()+RIGHT), bearing_line, radius=1.5).point_from_proportion(0.5)
        )
        
        self.play(Create(d_line), Write(d_label), Create(bearing_line), Create(theta), Write(theta_label))
        self.wait(1)

        # Your formula
        formula = MathTex(r"\Delta t = \frac{d \cdot \sin(\theta)}{c}", font_size=45).shift(DOWN*2.5)
        self.play(Write(formula))
        self.wait(1)

        # Solve for theta
        formula_solved = MathTex(r"\theta = \arcsin\left( \frac{c \cdot \Delta t}{d} \right)", font_size=45).move_to(formula)
        self.play(Transform(formula, formula_solved))
        self.wait(1)

        # "Target Acquired"
        bearing_line.set_color(GREEN)
        target_text = Tex("Bearing Calculated!", color=GREEN).next_to(formula, DOWN, buff=0.5)
        self.play(Indicate(bearing_line, color=GREEN, scale_factor=1.1), Write(target_text))
        self.wait(3)
