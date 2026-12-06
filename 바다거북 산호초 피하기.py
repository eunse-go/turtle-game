import turtle
import random
import time

# ==========================================
# 1. 화면 설정
# ==========================================
wn = turtle.Screen()
wn.title("Sea Turtle Runner - 바닷속 산호초 피하기")
wn.bgcolor("#E0F7FA")
wn.setup(width=800, height=400)
wn.tracer(0)

# ==========================================
# 2. 게임 상수 및 상태 변수
# ==========================================
GROUND_Y = -100
GRAVITY = -0.85
JUMP_STRENGTH = 15.5
INITIAL_SPEED = 4.8
MAX_SPEED = 14.0

score = 0
high_score = 0
game_speed = INITIAL_SPEED
is_jumping = False
dino_vy = 0.0
game_over = False
is_night = False

# ==========================================
# 3. 배경(해저 모래 바닥 & 기포) 설정
# ==========================================
ground = turtle.Turtle()
ground.hideturtle()
ground.penup()
ground.color("#D4A373")
ground.pensize(3)

def draw_ground():
    ground.clear()
    ground.goto(-400, GROUND_Y - 15)
    ground.pendown()
    ground.goto(400, GROUND_Y - 15)
    ground.penup()

draw_ground()

bubbles = []
for _ in range(8):
    b = turtle.Turtle()
    b.shape("circle")
    b.color("#B2EBF2")
    b.shapesize(stretch_wid=random.uniform(0.3, 0.7), stretch_len=random.uniform(0.3, 0.7))
    b.penup()
    b.goto(random.randint(-380, 380), random.randint(-60, 150))
    bubbles.append(b)

# ==========================================
# 4. 주인공(심플한 바다거북) 객체 설정
# ==========================================
dino = turtle.Turtle()
dino.shape("turtle")
dino.color("#059669", "#34D399")
dino.shapesize(stretch_wid=2.1, stretch_len=2.1)
dino.setheading(0)
dino.penup()
dino.goto(-280, GROUND_Y)

# ==========================================
# 5. 장애물(산호초) 관리 리스트
# ==========================================
obstacles = []

def spawn_coral():
    coral = turtle.Turtle()
    coral.shape("square")
    coral.color(random.choice(["#FF6B6B", "#FF8E72", "#F06595", "#FF922B"]))
    height_scale = random.choice([1.8, 2.4, 3.0])
    width_scale = random.choice([0.9, 1.3])
    coral.shapesize(stretch_wid=height_scale, stretch_len=width_scale)
    coral.penup()
    y_offset = GROUND_Y + (height_scale * 10) - 15
    coral.goto(430, y_offset)
    obstacles.append(coral)

spawn_coral()

# ==========================================
# 6. 점수판 및 안내 문구 (HUD)
# ==========================================
hud = turtle.Turtle()
hud.hideturtle()
hud.penup()
hud.color("#004D40")

msg = turtle.Turtle()
msg.hideturtle()
msg.penup()
msg.color("#004D40")

def update_hud():
    hud.clear()
    hud.goto(360, 150)
    hud.write(
        f"HI {int(high_score):05d}   {int(score):05d}",
        align="right",
        font=("Consolas", 16, "bold")
    )

# ==========================================
# 7. 조작 및 게임 제어 함수
# ==========================================
def jump():
    global is_jumping, dino_vy
    if not game_over and not is_jumping:
        is_jumping = True
        dino_vy = JUMP_STRENGTH

def restart_game():
    global score, game_speed, is_jumping, dino_vy, game_over, is_night
    if game_over:
        score = 0
        game_speed = INITIAL_SPEED
        is_jumping = False
        dino_vy = 0.0
        game_over = False
        is_night = False

        apply_theme(night=False)
        dino.goto(-280, GROUND_Y)
        msg.clear()

        for obs in obstacles:
            obs.hideturtle()
        obstacles.clear()
        spawn_coral()
        update_hud()

def apply_theme(night):
    if night:
        wn.bgcolor("#0A192F")
        ground.color("#4A5568")
        dino.color("#10B981", "#6EE7B7")
        hud.color("#E0F7FA")
        msg.color("#E0F7FA")
        for b in bubbles:
            b.color("#1D3557")
    else:
        wn.bgcolor("#E0F7FA")
        ground.color("#D4A373")
        dino.color("#059669", "#34D399")
        hud.color("#004D40")
        msg.color("#004D40")
        for b in bubbles:
            b.color("#B2EBF2")
    draw_ground()

wn.listen()
wn.onkeypress(jump, "space")
wn.onkeypress(jump, "Up")
wn.onkeypress(restart_game, "r")
wn.onkeypress(restart_game, "R")

update_hud()

# ==========================================
# 8. 메인 게임 루프
# ==========================================
try:
    while True:
        wn.update()
        time.sleep(0.016)

        if not game_over:
            score += 0.2
            game_speed = min(MAX_SPEED, INITIAL_SPEED + (score * 0.012))
            update_hud()

            should_be_night = (int(score) // 500) % 2 == 1
            if should_be_night != is_night:
                is_night = should_be_night
                apply_theme(is_night)

            if is_jumping:
                dino.sety(dino.ycor() + dino_vy)
                dino_vy += GRAVITY

                if dino.ycor() <= GROUND_Y:
                    dino.sety(GROUND_Y)
                    is_jumping = False
                    dino_vy = 0.0

            for b in bubbles:
                b.setx(b.xcor() - (game_speed * 0.3))
                b.sety(b.ycor() + 0.4)
                if b.xcor() < -420 or b.ycor() > 180:
                    b.goto(random.randint(350, 440), random.randint(-80, 60))

            if len(obstacles) == 0 or obstacles[-1].xcor() < random.randint(50, 220):
                spawn_coral()

            for obs in obstacles[:]:
                obs.setx(obs.xcor() - game_speed)

                if obs.xcor() < -430:
                    obs.hideturtle()
                    obstacles.remove(obs)
                    continue

                if abs(dino.xcor() - obs.xcor()) < 22 and abs(dino.ycor() - obs.ycor()) < 28:
                    game_over = True
                    if score > high_score:
                        high_score = score
                    update_hud()

                    msg.goto(0, 25)
                    msg.write("G A M E   O V E R", align="center", font=("Arial", 26, "bold"))
                    msg.goto(0, -15)
                    msg.write("다시 시작하려면 'R' 키를 누르세요", align="center", font=("Noto Sans KR", 13, "normal"))

except turtle.Terminator:
    pass