from manim import *

class Scene3_Light(Scene):
    def construct(self):
        # 1. Setup the scene
        title = Title("The Point of No Return")
        bh_center = ORIGIN
        event_horizon = Circle(
            radius=2, 
            color=RED, 
            fill_color=BLACK, 
            fill_opacity=1
        )
        
        self.add(title, event_horizon)

        # 2. Photon 1: Gravitational Lensing (far away)
        text1 = Text("Light that passes far away is bent.", font_size=30).to_edge(UP, buff=1.5)
        
        # === FIX IS HERE ===
        # Renamed arguments to match the new Manim API
        path1 = CubicBezier(
            start_anchor=LEFT*7 + UP*3.5,
            start_handle=LEFT*2 + UP*3.5,
            end_handle=RIGHT*2 + UP*2.5,
            end_anchor=RIGHT*7 + UP*2.5
        )
        # === END OF FIX ===
        
        photon1 = Dot(color=YELLOW, radius=0.1)
        
        self.play(Write(text1))
        self.play(MoveAlongPath(photon1, path1, rate_func=linear, run_time=3))
        self.play(FadeOut(photon1, text1))

        # 3. Photon 2: Photon Sphere (very close orbit)
        text2 = Text("Light can get 'trapped' in orbit.", font_size=30).to_edge(UP, buff=1.5)
        path2 = ParametricFunction(
            lambda t: np.array([
                2.5 * np.cos(t), # Just outside the event horizon
                2.5 * np.sin(t),
                0
            ]),
            t_range=[0, 4 * PI],
            color=YELLOW
        )
        
        photon2 = Dot(color=YELLOW, radius=0.1)

        self.play(Write(text2))
        self.play(MoveAlongPath(photon2, path2, rate_func=linear, run_time=4))
        self.play(FadeOut(photon2, text2))

        # 4. Photon 3: Trapped (crosses the horizon)
        text3 = Text("But light that crosses the horizon...", font_size=30).to_edge(UP, buff=1.5)
        text4 = Text("...can NEVER escape.", font_size=40, color=RED).to_edge(UP, buff=1.5)
        
        path3 = Line(LEFT*7 + UP*1, bh_center + LEFT*0.2) # Aim just inside
        
        photon3 = Dot(color=YELLOW, radius=0.1)

        self.play(Write(text3))
        self.play(MoveAlongPath(photon3, path3, rate_func=linear, run_time=2))
        
        # It's inside. Now, show it's trapped.
        self.play(Transform(text3, text4))
        self.play(
            photon3.animate.shift(RIGHT*0.1 + DOWN*0.1), # Show it trying to move
            Wiggle(photon3, scale_factor=0.5),           # Vibrate
            run_time=2
        )
        self.play(FadeOut(photon3, scale=0.1)) # Fade to black
        self.wait(2)
