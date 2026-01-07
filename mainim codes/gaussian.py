from manim import *

# This is our scene. Manim renders this class.
class GaussianStep(Scene):
    def construct(self):
        # 1. SETUP THE SCENE
        # Set a default font size
        MathTex.set_default(font_size=40)
        
        # Define our two matrices: the start, and the end of the first step
        # Note: I've pre-calculated the first step R2 = R2 + 1.5*R1
        matrix_start = [
            [2., 1., -1., 8.],
            [-3., -1., 2., -11.],
            [-2., 1., 2., -3.]
        ]
        
        matrix_step1 = [
            [2., 1., -1., 8.],
            [0., 0.5, 0.5, 1.],  # This is the new R2
            [-2., 1., 2., -3.]
        ]

        # 2. CREATE THE MOBJECTS (Matrix, Text)
        
        # Create the initial matrix Mobject
        m_start = Matrix(matrix_start, h_buff=1.5)
        m_start.to_edge(UP)

        # Create the text for the operation
        op_text = MathTex(
            r"R_2 \rightarrow R_2 + \left(\frac{3}{2}\right) \cdot R_1",
            r"R_2 \rightarrow R_2 + 1.5 \cdot R_1"
        )
        op_text.next_to(m_start, DOWN, buff=0.5)

        # Create the final matrix Mobject (we'll swap it in later)
        m_step1 = Matrix(matrix_step1, h_buff=1.5)
        m_step1.to_edge(UP) # Position it in the same place as the first one


        # 3. DEFINE THE ANIMATION
        
        # Show the initial matrix
        self.play(Write(m_start), run_time=1)
        self.wait(1)

        # Show the operation we're about to do
        self.play(Write(op_text[0]))
        self.wait(1)
        self.play(Transform(op_text[0], op_text[1])) # Show decimal version
        self.wait(1)

        # --- This is the 3Blue1Brown "magic" ---
        
        # Highlight the pivot row (R1) in yellow
        pivot_row = m_start.get_rows()[0]
        self.play(Indicate(pivot_row, color=YELLOW, scale_factor=1.1))
        
        # Highlight the target row (R2) in red
        target_row = m_start.get_rows()[1]
        self.play(Indicate(target_row, color=RED, scale_factor=1.1))
        self.wait(1)

        # Create a box around the element we want to zero out
        target_element = m_start.get_entries()[4] # -3.0
        target_box = SurroundingRectangle(target_element, buff=0.1, color=RED)
        self.play(Create(target_box))
        self.wait(1)

        # Transform the original matrix into the new matrix
        # This will auto-animate all the numbers changing!
        self.play(
            ReplacementTransform(m_start, m_step1), # Swap old matrix for new one
            FadeOut(target_box),                 # Remove the highlight box
            FadeOut(op_text)                     # Remove the text
        )

        # Highlight the new zero to show it worked
        new_zero = m_step1.get_entries()[4] # The new 0.
        self.play(Wiggle(new_zero, scale_factor=2, color=GREEN))
        self.wait(2)
        
        # You would then continue to animate the next step (for R3) here...