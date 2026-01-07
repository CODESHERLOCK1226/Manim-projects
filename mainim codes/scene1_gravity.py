from manim import *

class Scene1_Gravity(ThreeDScene):
    def construct(self):
        # 1. Add Title
        title = Title("What is a Black Hole?").to_edge(UP)
        subtitle = Text("First, let's understand gravity.").next_to(title, DOWN, buff=0.2)
        self.add(title, subtitle)
        self.wait(1)

        # 2. Create the "fabric" of spacetime
        grid = Surface(
            lambda u, v: np.array([u, v, 0]),
            u_range=[-8, 8],
            v_range=[-8, 8],
            resolution=(20, 20),
            fill_opacity=0.2
        )
        grid.set_stroke(color=GRAY, width=1)
        
        # 3. Define the warping function
        def warp_func(pos):
            # Warps the z-coordinate based on distance from the center
            # A simple 1/r^2 style curve
            dist = np.linalg.norm(pos)
            if dist == 0:
                return np.array([pos[0], pos[1], -4]) # Singularity
            
            # Warp z, and pull u,v in slightly
            z = -4 / (dist + 1)
            u = pos[0] * 0.8
            v = pos[1] * 0.8
            return np.array([u, v, z])

        # 4. Show the grid
        self.play(Create(grid))
        
        # 5. Move camera to a 3D view
        self.move_camera(phi=60*DEGREES, theta=-45*DEGREES, run_time=1.5)
        self.wait(1)

        # 6. Introduce a "Star" and warp spacetime
        text_star = Text("A massive object...").to_corner(UL)
        self.add_fixed_in_frame_mobjects(text_star) # Makes text stay in place
        
        star = Dot3D(point=ORIGIN, radius=0.5, color=YELLOW)
        
        self.play(Write(text_star), FadeIn(star, scale=0.5))
        self.play(grid.animate.apply_function(warp_func), run_time=3)
        self.wait(1)

        # 7. Show an object "orbiting"
        text_orbit = Text("...warps the fabric of spacetime.").to_corner(UL)
        
        planet = Dot3D(point=[4,0,0], radius=0.2, color=BLUE)
        
        # Define a path along the curved grid
        orbit_path = ParametricFunction(
            lambda t: np.array([
                4 * np.cos(t) * 0.8, # 0.8 to match the warped 'u'
                4 * np.sin(t) * 0.8, # 0.8 to match the warped 'v'
                -4 / (np.linalg.norm([4 * np.cos(t), 4 * np.sin(t)]) + 1) # z
            ]),
            t_range=[0, 2 * PI],
            color=BLUE
        )
        
        self.play(Transform(text_star, text_orbit), Create(planet))
        self.play(
            MoveAlongPath(planet, orbit_path),
            run_time=4,
            rate_func=linear
        )
        
        # 8. Define a Black Hole
        text_bh = Text("A Black Hole is an object...").to_corner(UL)
        text_bh_2 = Text("...so dense, it warps spacetime infinitely.").to_corner(UL)
        
        # Animate to an "infinitely" deep warp
        self.play(
            grid.animate.apply_function(
                lambda pos: np.array([
                    pos[0] * 0.4, 
                    pos[1] * 0.4, 
                    -8 / (np.linalg.norm(pos) * 0.5 + 0.1)
                ])
            ),
            star.animate.become(Dot(ORIGIN, color=BLACK, radius=0.05)),
            FadeOut(planet),
            Transform(text_star, text_bh),
            run_time=3
        )
        self.play(Transform(text_star, text_bh_2))
        self.wait(2)