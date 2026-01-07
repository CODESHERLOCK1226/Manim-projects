from manim import *

class FullGaussianElimination(Scene):
    def construct(self):
        # 0. SETUP
        # Set a title
        title = Title("Gaussian Elimination: Full Process")
        self.add(title)

        # This is the FULL starting matrix that leads to your screenshot
        matrix_data = [
            [2200., 1100., -1100., 8800.],
            [-3., -1., 2., -11.],
            [-2., 1., 2., -3.]
        ]
        
        # --- FIX: Set horizontal spacing to 2.5 to prevent overlap ---
        h_spacing = 2.5 
        
        matrix = Matrix(matrix_data, h_buff=h_spacing)
        matrix.to_edge(LEFT, buff=1.0)

        # Show the initial matrix
        self.play(Write(matrix))
        self.wait(1)

        # ----------------------------------------
        # PHASE 1: FORWARD ELIMINATION
        # (This is the part I'm adding back in)
        # ----------------------------------------
        phase1_text = Text("Phase 1: Forward Elimination").to_edge(UP, buff=1.5)
        self.play(Transform(title, phase1_text))
        self.wait(1)

        # --- STEP 1.1: Zero out R2, C1 ---
        # Factor = -3 / 2200
        op1_text = MathTex(r"R_2 \rightarrow R_2 - \left(\frac{-3}{2200}\right) R_1")
        op1_text.next_to(matrix, RIGHT, buff=0.5).scale(0.8)
        
        pivot_row_r1 = matrix.get_rows()[0]
        target_row_r2 = matrix.get_rows()[1]
        
        self.play(Write(op1_text))
        self.play(Indicate(pivot_row_r1, color=YELLOW, scale_factor=1.1),
                  Indicate(target_row_r2, color=RED, scale_factor=1.1))
        self.wait(1)

        # Define the new matrix state
        matrix_step1_data = [
            [2200., 1100., -1100., 8800.],
            [0., 0.5, 0.5, 1.],
            [-2., 1., 2., -3.]
        ]
        matrix_step1 = Matrix(matrix_step1_data, h_buff=h_spacing).move_to(matrix)
        
        # Animate the transformation
        self.play(ReplacementTransform(matrix, matrix_step1), FadeOut(op1_text))
        matrix = matrix_step1  # Update our reference
        self.wait(1)

        # --- STEP 1.2: Zero out R3, C1 ---
        # Factor = -2 / 2200
        op2_text = MathTex(r"R_3 \rightarrow R_3 - \left(\frac{-2}{2200}\right) R_1")
        op2_text.next_to(matrix, RIGHT, buff=0.5).scale(0.8)

        target_row_r3 = matrix.get_rows()[2]
        self.play(Write(op2_text))
        self.play(Indicate(pivot_row_r1, color=YELLOW, scale_factor=1.1),
                  Indicate(target_row_r3, color=RED, scale_factor=1.1))
        self.wait(1)

        matrix_step2_data = [
            [2200., 1100., -1100., 8800.],
            [0., 0.5, 0.5, 1.],
            [0., 2., 1., 5.]
        ]
        matrix_step2 = Matrix(matrix_step2_data, h_buff=h_spacing).move_to(matrix)

        self.play(ReplacementTransform(matrix, matrix_step2), FadeOut(op2_text))
        matrix = matrix_step2 # Update our reference
        self.wait(1)
        
        # --- STEP 1.3: Zero out R3, C2 ---
        # Factor = 2 / 0.5 = 4
        pivot_row_r2 = matrix.get_rows()[1] 
        
        op3_text = MathTex(r"R_3 \rightarrow R_3 - \left(\frac{2}{0.5}\right) R_2", r"\Rightarrow R_3 - 4.0 R_2")
        op3_text.next_to(matrix, RIGHT, buff=0.5).scale(0.8)

        self.play(Write(op3_text[0]))
        self.play(Indicate(pivot_row_r2, color=YELLOW, scale_factor=1.1),
                  Indicate(target_row_r3, color=RED, scale_factor=1.1))
        self.play(Transform(op3_text[0], op3_text[1]))
        self.wait(1)
        
        # This is the final triangular matrix from your screenshot
        matrix_step3_data = [
            [2200., 1100., -1100., 8800.],
            [0., 0.5, 0.5, 1.],
            [0., 0., -1., 1.]
        ]
        matrix_step3 = Matrix(matrix_step3_data, h_buff=h_spacing).move_to(matrix)

        self.play(ReplacementTransform(matrix, matrix_step3), FadeOut(op3_text))
        matrix = matrix_step3 # Update our reference

        # Show a box around the final triangular form
        triangular_box = SurroundingRectangle(
            matrix.get_entries()[:3] + matrix.get_entries()[5:7] + matrix.get_entries()[10:11],
            color=GREEN, buff=0.2
        )
        self.play(Create(triangular_box))
        self.wait(2)

        # ----------------------------------------
        # PHASE 2: BACK SUBSTITUTION
        # (This part was already correct)
        # ----------------------------------------
        phase2_text = Text("Phase 2: Back Substitution").to_edge(UP, buff=1.5)
        self.play(Transform(title, phase2_text), FadeOut(triangular_box))
        self.wait(1)

        # Create MathTex equations from the final matrix
        eq1 = MathTex(r"2200x_1 + 1100x_2 - 1100x_3 = 8800")
        eq2 = MathTex(r"0.5x_2 + 0.5x_3 = 1")
        eq3 = MathTex(r"-1x_3 = 1") # Using 1 to get a clean solution
        
        eq_group = VGroup(eq1, eq2, eq3).arrange(DOWN, aligned_edge=LEFT)
        eq_group.next_to(matrix, RIGHT, buff=0.5)
        
        self.play(Write(eq_group))
        self.wait(1)

        # --- STEP 2.1: Solve for x3 ---
        self.play(Indicate(eq3, color=GREEN, scale_factor=1.2))
        self.wait(0.5)
        
        sol3 = MathTex(r"x_3 = -1")
        sol3.move_to(eq3).align_to(eq_group, LEFT)
        sol3_box = SurroundingRectangle(sol3, color=GREEN)
        
        self.play(Transform(eq3, sol3))
        self.play(Create(sol3_box))
        self.wait(1)

        # --- STEP 2.2: Solve for x2 ---
        self.play(Indicate(eq2, color=YELLOW, scale_factor=1.2))
        
        # Animate the substitution
        sub2_text = MathTex(r"0.5x_2 + 0.5(-1) = 1")
        sub2_text.move_to(eq2).align_to(eq_group, LEFT)
        self.play(Transform(eq2, sub2_text))
        self.wait(1)
        
        sol2_mid = MathTex(r"0.5x_2 = 1.5")
        sol2_mid.move_to(eq2).align_to(eq_group, LEFT)
        self.play(Transform(eq2, sol2_mid))
        self.wait(1)
        
        sol2 = MathTex(r"x_2 = 3")
        sol2.move_to(eq2).align_to(eq_group, LEFT)
        sol2_box = SurroundingRectangle(sol2, color=YELLOW)
        
        self.play(Transform(eq2, sol2))
        self.play(Create(sol2_box))
        self.wait(1)

        # --- STEP 2.3: Solve for x1 ---
        self.play(Indicate(eq1, color=ORANGE, scale_factor=1.2))
        
        # Animate the substitution
        sub1_text = MathTex(r"2200x_1 + 1100(3) - 1100(-1) = 8800")
        sub1_text.move_to(eq1).align_to(eq_group, LEFT)
        self.play(Transform(eq1, sub1_text))
        self.wait(1)
        
        sol1_mid = MathTex(r"2200x_1 + 3300 + 1100 = 8800")
        sol1_mid.move_to(eq1).align_to(eq_group, LEFT)
        self.play(Transform(eq1, sol1_mid))
        self.wait(1)

        sol1_mid2 = MathTex(r"2200x_1 = 4400")
        sol1_mid2.move_to(eq1).align_to(eq_group, LEFT)
        self.play(Transform(eq1, sol1_mid2))
        self.wait(1)
        
        sol1 = MathTex(r"x_1 = 2")
        sol1.move_to(eq1).align_to(eq_group, LEFT)
        sol1_box = SurroundingRectangle(sol1, color=ORANGE)
        
        self.play(Transform(eq1, sol1))
        self.play(Create(sol1_box))
        self.wait(2)

        # ----------------------------------------
        # PHASE 3: FINAL SOLUTION
        # ----------------------------------------
        final_text = Text("Solution Found!").to_edge(UP, buff=1.5)
        self.play(Transform(title, final_text), FadeOut(matrix))
        
        # Group the solutions and move to center
        solution_group = VGroup(sol1_box, sol2_box, sol3_box, eq1, eq2, eq3)
        
        solution_vector = Matrix(
            [[2], [3], [-1]],
            left_bracket="(",
            right_bracket=")",
            h_buff=h_spacing  # Use the same spacing
        )
        solution_vector.scale(1.5).next_to(solution_group, RIGHT, buff=1.0)
        
        solution_label = MathTex(r"\vec{x} =").scale(1.5).next_to(solution_vector, LEFT)
        
        self.play(
            solution_group.animate.arrange(DOWN, aligned_edge=LEFT).to_edge(LEFT, buff=2)
        )
        self.play(Write(solution_label), Write(solution_vector))
        self.wait(4)
