import turtle
import random
import time

# ==========================================
# 1. 화면(Window) 초기 설정
# ==========================================
wn = turtle.Screen()
wn.title("T-Rex Runner - TurtleGraphics")
wn.bgcolor("#F7F7F5")  # 낮 테마 배경색
wn.setup(width=800, height=400)
wn.tracer(0)  # 부드러운 애니메이션을 위한 수동 프레임 갱신 설정

# ==========================================
# 2. 게임 상태 및 물리 변수
# ==========================================
GROUND_Y = -100          # 지면 Y 좌표
GRAVITY = -1.1           # 중력 가속도
JUMP_STRENGTH = 17.5     # 점프 초기 속도

score = 0
high_score = 0
game_speed = 9.0
is_jumping = False
dino_vy = 0.0
game_over = False
is_night = False

# ==========================================
# 3. 지면 및 배경 구름 객체 생성
# ==========================================
ground = turtle.Turtle()
ground.hideturtle()
ground.penup()
ground.pensize(3)
ground.color("#535353")

def draw_ground():
    ground.clear()
    ground.goto(-400, GROUND_Y - 15)
    ground.pendown()
    ground.goto(400, GROUND_Y - 15)
    ground.penup()

draw_ground()

# 배경 구름 생성 (원근감 연출)
clouds = []
for i in range(3):
    cloud = turtle.Turtle()
    cloud.shape("circle")
    cloud.shapesize(stretch_wid=1.2, stretch_len=3.0)
    cloud.color("#D3D3D3")
    cloud.penup()
    cloud.goto(random.randint(-300, 380) + i * 150, random.randint(40, 120))
    clouds.append(cloud)

# ==========================================
# 4. 주인공(공룡) 객체 설정 (도트 감성 조합)
# ==========================================
# 기본 커스텀 공룡 모양 등록 (Polygon)
dino_shape = (
    (-12, -15), (-12, 5), (-4, 5), (-4, 20), (14, 20),
    (14, 10), (4, 10), (4, 4), (10, 4), (10, 0),
    (4, 0), (4, -15), (0, -15), (0, -8), (-6, -8), (-6, -15)
)
wn.register_shape("trex", dino_shape)

dino = turtle.Turtle()
dino.shape("trex")
dino.color("#2D6A4F")
dino.shapesize(stretch_wid=1.4, stretch_len=1.4)
dino.setheading(90)
dino.penup()
dino.goto(-280, GROUND_Y)

# ==========================================
# 5. 장애물(선인장) 관리 리스트
# ==========================================
obstacles = []

def spawn_cactus():
    cactus = turtle.Turtle()
    cactus.shape("square")
    cactus.color("#D97706")
    # 선인장 크기 다양화 (단일 선인장 / 큰 선인장)
    height_scale = random.choice([1.8, 2.4, 3.0])
    width_scale = random.choice([0.9, 1.3])
    cactus.shapesize(stretch_wid=height_scale, stretch_len=width_scale)
    cactus.penup()
    # 지면 높이에 맞춰 Y 좌표 보정
    y_offset = GROUND_Y + (height_scale * 10) - 15
    cactus.goto(430, y_offset)
    obstacles.append(cactus)

# 첫 선인장 생성
spawn_cactus()

# ==========================================
# 6. 점수판 및 안내 문구 (HUD)
# ==========================================
hud = turtle.Turtle()
hud.hideturtle()
hud.penup()
hud.color("#1C1E21")

msg = turtle.Turtle()
msg.hideturtle()
msg.penup()
msg.color("#1C1E21")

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
        game_speed = 9.0
        is_jumping = False
        dino_vy = 0.0
        game_over = False
        is_night = False

        # 낮 테마로 복구
        apply_theme(night=False)
        dino.goto(-280, GROUND_Y)
        msg.clear()

        # 기존 장애물 제거 후 새로 생성
        for obs in obstacles:
            obs.hideturtle()
        obstacles.clear()
        spawn_cactus()
        update_hud()

def apply_theme(night):
    if night:
        wn.bgcolor("#1C1E21")
        ground.color("#9CA3AF")
        dino.color("#34D399")
        hud.color("#F7F7F5")
        msg.color("#F7F7F5")
        for c in clouds:
            c.color("#374151")
    else:
        wn.bgcolor("#F7F7F5")
        ground.color("#535353")
        dino.color("#2D6A4F")
        hud.color("#1C1E21")
        msg.color("#1C1E21")
        for c in clouds:
            c.color("#D3D3D3")
    draw_ground()

# 키보드 이벤트 바인딩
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
        time.sleep(0.016)  # 약 60 FPS 유지

        if not game_over:
            # 1) 점수 및 난이도(속도) 증가
            score += 0.25
            game_speed = 9.0 + (int(score) // 100) * 0.8
            update_hud()

            # 2) 500점 단위로 낮/밤 테마 전환
            should_be_night = (int(score) // 500) % 2 == 1
            if should_be_night != is_night:
                is_night = should_be_night
                apply_theme(is_night)

            # 3) 공룡 점프 물리 연산 (포물선 운동)
            if is_jumping:
                dino.sety(dino.ycor() + dino_vy)
                dino_vy += GRAVITY

                # 지면 착지 판정
                if dino.ycor() <= GROUND_Y:
                    dino.sety(GROUND_Y)
                    is_jumping = False
                    dino_vy = 0.0

            # 4) 배경 구름 이동
            for cloud in clouds:
                cloud.setx(cloud.xcor() - (game_speed * 0.25))
                if cloud.xcor() < -440:
                    cloud.goto(440, random.randint(40, 120))

            # 5) 장애물(선인장) 생성 및 이동
            if len(obstacles) == 0 or obstacles[-1].xcor() < random.randint(50, 220):
                spawn_cactus()

            for obs in obstacles[:]:
                obs.setx(obs.xcor() - game_speed)

                # 화면 왼쪽을 벗어난 장애물 제거
                if obs.xcor() < -430:
                    obs.hideturtle()
                    obstacles.remove(obs)
                    continue

                # 6) 충돌 판정 (공룡과 선인장 거리 비교)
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
    # 창을 닫았을 때 정상 종료 처리
    pass
