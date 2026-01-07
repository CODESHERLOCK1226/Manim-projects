from manim import *
import numpy as np

class HeatTransferGaussianElimination(Scene):
    def construct(self):
        # Scene 1: Problem Setup
        self.show_problem_setup()
        self.wait(2)
        self.clear()
        
        # Scene 2: Rod Visualization
        self.visualize_rod()
        self.wait(2)
        self.clear()
        
        # Scene 3: Finite Difference Equation
        self.show_finite_difference()
        self.wait(2)
        self.clear()
        
        # Scene 4: Matrix Formation
        self.show_matrix_formation()
        self.wait(2)
        self.clear()
        
        # Scene 5: Gaussian Elimination Steps
        self.gaussian_elimination_steps()
        self.wait(2)
        self.clear()
        
        # Scene 6: Back Substitution
        self.back_substitution()
        self.wait(2)
        self.clear()
        
        # Scene 7: Final Temperature Distribution
        self.show_temperature_distribution()
        self.wait(3)

    def show_problem_setup(self):
        title = Text("Heat Transfer Problem", font_size=48, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        problem_text = VGroup(
            Text("Steady-State Heat Conduction in a Rod", font_size=36),
            Text("Length L = 1 m", font_size=28),
            Text("k = 50 W/m·K (thermal conductivity)", font_size=28),
            Text("T₁ = 100°C (left end)", font_size=28, color=RED),
            Text("T₅ = 0°C (right end)", font_size=28, color=BLUE),
            Text("5 nodes, find T₂, T₃, T₄", font_size=28, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        problem_text.next_to(title, DOWN, buff=0.5)
        
        self.play(FadeIn(problem_text, shift=UP))

    def visualize_rod(self):
        title = Text("Rod Discretization", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Draw the rod
        rod = Rectangle(width=8, height=1, color=WHITE, fill_opacity=0.3)
        rod.shift(DOWN * 0.5)
        
        # Temperature gradient color
        rod_gradient = VGroup(*[
            Rectangle(width=2, height=1, fill_opacity=0.6)
            .set_color(interpolate_color(RED, BLUE, i/4))
            .move_to(rod.get_left() + RIGHT * (2*i + 1))
            for i in range(4)
        ])
        
        # Nodes
        nodes = VGroup(*[
            Dot(point=rod.get_left() + RIGHT * 2 * i, radius=0.1, color=YELLOW)
            for i in range(5)
        ])
        
        # Node labels
        node_labels = VGroup(*[
            MathTex(f"T_{i+1}", font_size=32)
            .next_to(nodes[i], UP, buff=0.3)
            for i in range(5)
        ])
        
        # Temperature values
        temp_values = VGroup(
            MathTex("100°C", font_size=28, color=RED).next_to(nodes[0], DOWN, buff=0.3),
            MathTex("?", font_size=28, color=YELLOW).next_to(nodes[1], DOWN, buff=0.3),
            MathTex("?", font_size=28, color=YELLOW).next_to(nodes[2], DOWN, buff=0.3),
            MathTex("?", font_size=28, color=YELLOW).next_to(nodes[3], DOWN, buff=0.3),
            MathTex("0°C", font_size=28, color=BLUE).next_to(nodes[4], DOWN, buff=0.3),
        )
        
        self.play(Create(rod))
        self.play(FadeIn(rod_gradient))
        self.play(Create(nodes), Write(node_labels))
        self.play(Write(temp_values))

    def show_finite_difference(self):
        title = Text("Finite Difference Approximation", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        eq1 = MathTex(r"\frac{d^2T}{dx^2} = 0", font_size=40)
        eq1.shift(UP * 1.5)
        
        arrow = Arrow(start=UP*0.8, end=DOWN*0.2, color=YELLOW)
        
        eq2 = MathTex(r"\frac{T_{i+1} - 2T_i + T_{i-1}}{(\Delta x)^2} = 0", font_size=40)
        eq2.shift(DOWN * 1)
        
        simplified = MathTex(r"T_{i+1} - 2T_i + T_{i-1} = 0", font_size=40, color=GREEN)
        simplified.shift(DOWN * 2.5)
        
        self.play(Write(eq1))
        self.play(Create(arrow))
        self.play(Write(eq2))
        self.wait(1)
        self.play(Write(simplified))

    def show_matrix_formation(self):
        title = Text("System of Equations → Matrix Form", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        equations = VGroup(
            MathTex(r"T_1 - 2T_2 + T_3 = 0", font_size=32),
            MathTex(r"T_2 - 2T_3 + T_4 = 0", font_size=32),
            MathTex(r"T_3 - 2T_4 + T_5 = 0", font_size=32),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        equations.shift(LEFT * 2 + UP * 0.5)
        
        boundary = VGroup(
            MathTex(r"T_1 = 100°C", font_size=28, color=RED),
            MathTex(r"T_5 = 0°C", font_size=28, color=BLUE),
        ).arrange(DOWN, buff=0.3)
        boundary.next_to(equations, DOWN, buff=0.5)
        
        self.play(Write(equations))
        self.play(Write(boundary))
        self.wait(1)
        
        # Show augmented matrix
        matrix = MathTex(r"""
        \left[\begin{array}{ccc|c}
        -2 & 1 & 0 & -100 \\
        1 & -2 & 1 & 0 \\
        0 & 1 & -2 & 0
        \end{array}\right]
        """, font_size=36)
        matrix.shift(RIGHT * 2 + DOWN * 1)
        
        self.play(FadeOut(equations), FadeOut(boundary))
        self.play(Write(matrix))

    def gaussian_elimination_steps(self):
        title = Text("Gaussian Elimination", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Step 1: Original Matrix
        step1_label = Text("Step 1: Augmented Matrix", font_size=28, color=YELLOW)
        step1_label.next_to(title, DOWN, buff=0.3)
        
        matrix1 = MathTex(r"""
        \left[\begin{array}{ccc|c}
        -2 & 1 & 0 & -100 \\
        1 & -2 & 1 & 0 \\
        0 & 1 & -2 & 0
        \end{array}\right]
        """, font_size=36)
        matrix1.shift(UP * 0.5)
        
        self.play(Write(step1_label))
        self.play(Write(matrix1))
        self.wait(2)
        
        # Step 2: Swap rows
        step2_label = Text("Step 2: Swap Row 1 ↔ Row 2", font_size=28, color=YELLOW)
        step2_label.move_to(step1_label)
        
        matrix2 = MathTex(r"""
        \left[\begin{array}{ccc|c}
        1 & -2 & 1 & 0 \\
        -2 & 1 & 0 & -100 \\
        0 & 1 & -2 & 0
        \end{array}\right]
        """, font_size=36)
        matrix2.move_to(matrix1)
        
        self.play(Transform(step1_label, step2_label))
        self.play(Transform(matrix1, matrix2))
        self.wait(2)
        
        # Step 3: Eliminate first column
        step3_label = Text("Step 3: R₂ ← R₂ + 2R₁", font_size=28, color=YELLOW)
        step3_label.move_to(step1_label)
        
        matrix3 = MathTex(r"""
        \left[\begin{array}{ccc|c}
        1 & -2 & 1 & 0 \\
        0 & -3 & 2 & -100 \\
        0 & 1 & -2 & 0
        \end{array}\right]
        """, font_size=36)
        matrix3.move_to(matrix1)
        
        self.play(Transform(step1_label, step3_label))
        self.play(Transform(matrix1, matrix3))
        self.wait(2)
        
        # Step 4: Swap rows 2 and 3
        step4_label = Text("Step 4: Swap Row 2 ↔ Row 3", font_size=28, color=YELLOW)
        step4_label.move_to(step1_label)
        
        matrix4 = MathTex(r"""
        \left[\begin{array}{ccc|c}
        1 & -2 & 1 & 0 \\
        0 & 1 & -2 & 0 \\
        0 & -3 & 2 & -100
        \end{array}\right]
        """, font_size=36)
        matrix4.move_to(matrix1)
        
        self.play(Transform(step1_label, step4_label))
        self.play(Transform(matrix1, matrix4))
        self.wait(2)
        
        # Step 5: Eliminate second column
        step5_label = Text("Step 5: R₃ ← R₃ + 3R₂", font_size=28, color=YELLOW)
        step5_label.move_to(step1_label)
        
        matrix5 = MathTex(r"""
        \left[\begin{array}{ccc|c}
        1 & -2 & 1 & 0 \\
        0 & 1 & -2 & 0 \\
        0 & 0 & -4 & -100
        \end{array}\right]
        """, font_size=36, color=GREEN)
        matrix5.move_to(matrix1)
        
        self.play(Transform(step1_label, step5_label))
        self.play(Transform(matrix1, matrix5))
        
        final_text = Text("Upper Triangular Form ✓", font_size=32, color=GREEN)
        final_text.next_to(matrix5, DOWN, buff=0.5)
        self.play(Write(final_text))
        self.wait(2)

    def back_substitution(self):
        title = Text("Back Substitution", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        matrix = MathTex(r"""
        \left[\begin{array}{ccc|c}
        1 & -2 & 1 & 0 \\
        0 & 1 & -2 & 0 \\
        0 & 0 & -4 & -100
        \end{array}\right]
        """, font_size=32)
        matrix.shift(LEFT * 3 + UP * 0.5)
        self.play(Write(matrix))
        
        # Solve T4
        solve1 = VGroup(
            MathTex(r"-4T_4 = -100", font_size=32),
            MathTex(r"T_4 = 25°C", font_size=32, color=YELLOW)
        ).arrange(DOWN, buff=0.3)
        solve1.shift(RIGHT * 2 + UP * 1)
        
        self.play(Write(solve1[0]))
        self.play(Write(solve1[1]))
        self.wait(1)
        
        # Solve T3
        solve2 = VGroup(
            MathTex(r"T_3 - 2(25) = 0", font_size=32),
            MathTex(r"T_3 = 50°C", font_size=32, color=YELLOW)
        ).arrange(DOWN, buff=0.3)
        solve2.next_to(solve1, DOWN, buff=0.5)
        
        self.play(Write(solve2[0]))
        self.play(Write(solve2[1]))
        self.wait(1)
        
        # Solve T2
        solve3 = VGroup(
            MathTex(r"T_2 - 2(50) + 25 = 0", font_size=32),
            MathTex(r"T_2 = 75°C", font_size=32, color=YELLOW)
        ).arrange(DOWN, buff=0.3)
        solve3.next_to(solve2, DOWN, buff=0.5)
        
        self.play(Write(solve3[0]))
        self.play(Write(solve3[1]))
        self.wait(2)

    def show_temperature_distribution(self):
        title = Text("Temperature Distribution", font_size=40, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Draw rod with temperature gradient
        rod = Rectangle(width=8, height=1.5, color=WHITE)
        rod.shift(DOWN * 0.5)
        
        # Temperature gradient
        gradient = VGroup(*[
            Rectangle(width=2, height=1.5, fill_opacity=0.8)
            .set_color(interpolate_color(RED, BLUE, i/4))
            .move_to(rod.get_left() + RIGHT * (2*i + 1))
            for i in range(4)
        ])
        
        # Nodes
        nodes = VGroup(*[
            Dot(point=rod.get_left() + RIGHT * 2 * i, radius=0.12, color=YELLOW)
            for i in range(5)
        ])
        
        # Temperature labels
        temps = ["100.00", "75.00", "50.00", "25.00", "0.00"]
        temp_labels = VGroup(*[
            VGroup(
                MathTex(f"T_{i+1}", font_size=28),
                MathTex(f"{temps[i]}°C", font_size=32, color=YELLOW)
            ).arrange(DOWN, buff=0.1).next_to(nodes[i], UP, buff=0.3)
            for i in range(5)
        ])
        
        self.play(Create(rod), FadeIn(gradient))
        self.play(Create(nodes))
        self.play(Write(temp_labels, lag_ratio=0.2))
        
        # Add graph
        axes = Axes(
            x_range=[0, 1, 0.25],
            y_range=[0, 110, 20],
            x_length=7,
            y_length=3,
            axis_config={"color": WHITE},
            tips=False
        )
        axes.shift(DOWN * 2.5)
        
        x_label = Text("Position (m)", font_size=24).next_to(axes.x_axis, DOWN)
        y_label = Text("Temperature (°C)", font_size=24).rotate(90*DEGREES).next_to(axes.y_axis, LEFT)
        
        # Plot points
        x_vals = [0, 0.25, 0.5, 0.75, 1.0]
        y_vals = [100, 75, 50, 25, 0]
        points = [axes.c2p(x, y) for x, y in zip(x_vals, y_vals)]
        
        graph = VMobject(color=YELLOW)
        graph.set_points_smoothly(points)
        
        dots = VGroup(*[Dot(p, color=RED, radius=0.08) for p in points])
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.play(Create(graph), Create(dots))
        
        solution_text = Text("Linear Temperature Distribution!", font_size=32, color=GREEN)
        solution_text.to_edge(DOWN, buff=0.5)
        self.play(Write(solution_text))