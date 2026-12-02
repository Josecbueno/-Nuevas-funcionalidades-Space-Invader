import pygame
from config import *
from player import Player
from obstacle import Obstacle
from powerup import PowerUp
from scores import top_scores, save_score
from assets import *
from bullet import Bullet
from enemy import Enemy
from enemy_bullet import EnemyBullet


# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Initialize sound system
pygame.mixer.init()

# Load sound effects
shoot_sound = pygame.mixer.Sound(
    find_asset("ElevenLabs_Choque_de_espadas_láser,_duelo_galáctico_épico.mp3")
)
explosion_sound = pygame.mixer.Sound(find_asset("sfx-whistle.mp3"))
damage_sound = pygame.mixer.Sound(find_asset("sfx-boing6.mp3"))

background = load_image(BACKGROUND_IMAGE, WIDTH)
# Adapt background to the game window
background = pygame.transform.scale(background, (WIDTH, HEIGHT))
# Background movement
background_y = 0
BACKGROUND_SPEED = 1.5
pygame.display.set_caption("Moving Player Game")
clock = pygame.time.Clock()


# Create player objects
player = Player(375, 530)
player2 = Player(100, 100, PLAYER_COLOR2, 2, PLAYER2_IMAGE)

selecting_players = True
num_players = 1
active_players = []

# Game objects
obstacles = []
powerups = []
bullets = []
enemies = []
enemy_bullets = []

# Game clock
game_time = 0
last_obstacle_spawn_time = 0
last_powerup_spawn_time = 0
last_enemy_spawn_time = 0

# Score
score = 0
best_scores = top_scores()
high_score = best_scores[0][1] if best_scores else 0

game_over = False
paused = False
entering_name = False
player_name = ""

survival_time = 0

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 26)


# GAME LOOP
running = True

while running:

    dt = clock.tick(FPS)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Player count selection
        elif selecting_players:

            if event.type == pygame.KEYDOWN and event.unicode in ("1", "2"):

                num_players = int(event.unicode)

                active_players = (
                    [player, player2]
                    if num_players == 2
                    else [player]
                )

                selecting_players = False

                game_time = 0
                last_obstacle_spawn_time = 0
                last_powerup_spawn_time = 0
                last_enemy_spawn_time = 0

        # Name entry after game over
        elif entering_name:

            if event.type == pygame.KEYDOWN:

                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                    save_score(
                        player_name.strip() or DEFAULT_PLAYER_NAME,
                        score
                    )

                    best_scores = top_scores()
                    entering_name = False

                elif event.key == pygame.K_BACKSPACE:

                    player_name = player_name[:-1]

                elif (
                    event.unicode.isprintable()
                    and event.unicode not in ("", ";")
                    and len(player_name) < MAX_NAME_LENGTH
                ):

                    player_name += event.unicode

        # Pause
        elif (
            event.type == pygame.KEYDOWN
            and event.key == pygame.K_ESCAPE
            and not game_over
        ):

            paused = not paused

        # Player controls
        elif event.type == pygame.KEYDOWN and not game_over and not paused:

            if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":

                player.change_speed(PLAYER_SPEED_STEP)

            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":

                player.change_speed(-PLAYER_SPEED_STEP)

            elif event.key == pygame.K_SPACE:

                if player.is_alive():

                    bullets.append(
                        Bullet(player.rect.centerx, player.rect.top)
                    )

                    shoot_sound.play()

        # Restart
        elif (
            event.type == pygame.KEYDOWN
            and event.key == pygame.K_r
            and game_over
        ):

            score = 0

            obstacles = []
            powerups = []
            bullets = []
            enemies = []
            enemy_bullets = []

            last_enemy_spawn_time = 0

            for each_player in (player, player2):

                each_player.reset_position()
                each_player.reset_lives()
                each_player.reset_effects()

            player.reset_speed()

            survival_time = 0
            game_over = False
            selecting_players = True


    # GAME UPDATE
    if not selecting_players and not game_over and not paused:

        game_time += dt
        # Move background
        background_y += BACKGROUND_SPEED * (dt / 16.67)

        if background_y >= HEIGHT:
            background_y = 0

            
        survival_time = game_time // 1000

        # Increasing difficulty
        difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL

        spawn_delay = max(
            MIN_SPAWN_OBSTACLE_DELAY,
            SPAWN_OBSTACLE_DELAY
            - difficulty_level * SPAWN_DELAY_DECREASE
        )

        # Spawn obstacles
        if game_time - last_obstacle_spawn_time > spawn_delay:

            obstacles.append(Obstacle())
            last_obstacle_spawn_time = game_time

        # Spawn enemies
        if game_time - last_enemy_spawn_time > 5000:

            enemies.append(Enemy())
            last_enemy_spawn_time = game_time

        # Spawn power-ups
        if game_time - last_powerup_spawn_time > POWERUP_SPAWN_DELAY:

            powerups.append(PowerUp())
            last_powerup_spawn_time = game_time

        # Players that still have lives
        alive_players = [
            p for p in active_players if p.is_alive()
        ]

        # Update temporary effects
        for alive_player in alive_players:

            alive_player.update_effects(game_time)

        # Move power-ups and collect them
        remaining_powerups = []

        for powerup in powerups:

            powerup.move()

            collector = None

            for alive_player in alive_players:

                if alive_player.rect.colliderect(powerup.rect):

                    collector = alive_player
                    break

            if collector:

                powerup.apply(collector, game_time)

            elif not powerup.is_off_screen():

                remaining_powerups.append(powerup)

        powerups = remaining_powerups


        # Move obstacles and check collisions with players
        for obstacle in obstacles:

            obstacle.move()

            for alive_player in alive_players:

                offset = (
                    obstacle.rect.x - alive_player.rect.x,
                    obstacle.rect.y - alive_player.rect.y
                )

                if alive_player.mask.overlap(obstacle.mask, offset):

                    if alive_player.take_hit(game_time):

                        damage_sound.play()


        # Move enemies and generate enemy bullets
        for enemy in enemies:

            enemy.move()

            new_bullet = enemy.shoot(game_time)

            if new_bullet is not None:

                enemy_bullets.append(new_bullet)


        # Move enemy bullets
        for enemy_bullet in enemy_bullets[:]:

            enemy_bullet.move()

            if enemy_bullet.is_off_screen():

                enemy_bullets.remove(enemy_bullet)


        # Check collisions between enemy bullets and players
        for enemy_bullet in enemy_bullets[:]:

            for alive_player in alive_players:

                if enemy_bullet.rect.colliderect(alive_player.rect):

                    enemy_bullets.remove(enemy_bullet)

                    if alive_player.take_hit(game_time):

                        damage_sound.play()

                    break


        # Check if all players have lost their lives
        if not any(p.is_alive() for p in active_players):

            game_over = True
            entering_name = True
            player_name = ""


        # Remove obstacles that leave the screen
        visible_obstacles = []

        for obstacle in obstacles:

            if not obstacle.is_off_screen():

                visible_obstacles.append(obstacle)

            else:

                score += 1
                high_score = max(high_score, score)

        obstacles = visible_obstacles


        # Update player positions
        if player.is_alive():

            player.moveArrows()

        if num_players == 2 and player2.is_alive():

            player2.moveWASD()


        # Move player bullets
        for bullet in bullets:

            bullet.move()

        # Remove bullets that leave the screen
        bullets = [
            bullet for bullet in bullets
            if not bullet.is_off_screen()
        ]


        # Detect collisions between player bullets and obstacles
        for bullet in bullets[:]:

            for obstacle in obstacles[:]:

                if bullet.rect.colliderect(obstacle.rect):

                    bullets.remove(bullet)
                    obstacles.remove(obstacle)

                    # Split meteor into fragments
                    fragments = obstacle.split()

                    obstacles.extend(fragments)

                    explosion_sound.play()

                    score += 5
                    high_score = max(high_score, score)

                    break


        # Detect collisions between player bullets and enemies
        for bullet in bullets[:]:

            for enemy in enemies[:]:

                if bullet.rect.colliderect(enemy.rect):

                    bullets.remove(bullet)
                    enemies.remove(enemy)

                    explosion_sound.play()

                    score += 10
                    high_score = max(high_score, score)

                    break


    # Draw scrolling background
    screen.blit(background, (0, int(background_y) - HEIGHT))
    screen.blit(background, (0, int(background_y)))


    # Player selection screen
    if selecting_players:

        title_text = font.render(
            "Number of players?",
            True,
            (255, 255, 255)
        )

        options_text = font.render(
            "Press 1 or 2",
            True,
            (255, 255, 255)
        )

        screen.blit(
            title_text,
            (
                WIDTH // 2 - title_text.get_width() // 2,
                HEIGHT // 2 - title_text.get_height()
            )
        )

        screen.blit(
            options_text,
            (
                WIDTH // 2 - options_text.get_width() // 2,
                HEIGHT // 2 + 10
            )
        )

        # Best saved scores
        ranking_y = HEIGHT // 2 + 70

        ranking_title = font.render(
            f"TOP {TOP_SCORES_COUNT}",
            True,
            (255, 215, 0)
        )

        screen.blit(
            ranking_title,
            (
                WIDTH // 2 - ranking_title.get_width() // 2,
                ranking_y
            )
        )

        if not best_scores:

            empty_text = small_font.render(
                "No scores yet",
                True,
                (200, 200, 200)
            )

            screen.blit(
                empty_text,
                (
                    WIDTH // 2 - empty_text.get_width() // 2,
                    ranking_y + 40
                )
            )

        for position, (name, saved_score) in enumerate(
            best_scores,
            start=1
        ):

            entry_text = small_font.render(
                f"{position}. {name}  {saved_score}",
                True,
                (255, 255, 255)
            )

            screen.blit(
                entry_text,
                (
                    WIDTH // 2 - entry_text.get_width() // 2,
                    ranking_y + 10 + position * 28
                )
            )

        pygame.display.flip()
        continue


    # Draw players
    for active_player in active_players:

        if active_player.is_alive():

            active_player.draw(screen, game_time)


    # Draw player bullets
    for bullet in bullets:

        bullet.draw(screen)


    # Draw enemy bullets
    for enemy_bullet in enemy_bullets:

        enemy_bullet.draw(screen)


    # Draw obstacles
    for obstacle in obstacles:

        obstacle.draw(screen)


    # Draw enemies
    for enemy in enemies:

        enemy.draw(screen)


    # Draw power-ups
    for powerup in powerups:

        powerup.draw(screen)


    # Display score
    score_text = font.render(
        f"Score: {score}    High Score: {high_score}",
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (10, 10))


    # Display survival time
    time_text = font.render(
        f"Time: {survival_time}s",
        True,
        (255, 255, 255)
    )

    screen.blit(time_text, (10, 40))


    # Display player speed
    speed_text = font.render(
        f"Speed: {player.current_speed()}",
        True,
        (255, 255, 255)
    )

    screen.blit(speed_text, (10, 70))


    # Display player lives
    lives_y = 100

    for index, active_player in enumerate(active_players, start=1):

        lives_text = font.render(
            f"P{index} Lives: {active_player.lives}",
            True,
            active_player.color
        )

        screen.blit(lives_text, (10, lives_y))

        # Display active effects
        effects = []

        if active_player.speed_boost:

            effects.append(
                f"SPEED {(active_player.speed_boost_until - game_time) // 1000 + 1}s"
            )

        if active_player.has_shield(game_time):

            effects.append(
                f"SHIELD {(active_player.shield_until - game_time) // 1000 + 1}s"
            )

        if effects:

            effects_text = small_font.render(
                "  ".join(effects),
                True,
                active_player.color
            )

            screen.blit(
                effects_text,
                (lives_text.get_width() + 25, lives_y + 4)
            )

        lives_y += 30


    # Game over message
    if game_over:

        game_over_text = font.render(
            "Game Over",
            True,
            (255, 0, 0)
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - game_over_text.get_height() // 2
            )
        )

        if entering_name:

            cursor = (
                "_"
                if (pygame.time.get_ticks() // 500) % 2 == 0
                else " "
            )

            name_text = font.render(
                f"Enter your name: {player_name}{cursor}",
                True,
                (255, 255, 255)
            )

            screen.blit(
                name_text,
                (
                    WIDTH // 2 - name_text.get_width() // 2,
                    HEIGHT // 2 + game_over_text.get_height()
                )
            )

            hint_text = small_font.render(
                "Press ENTER to save",
                True,
                (200, 200, 200)
            )

            screen.blit(
                hint_text,
                (
                    WIDTH // 2 - hint_text.get_width() // 2,
                    HEIGHT // 2 + game_over_text.get_height() + 40
                )
            )

        else:

            restart_text = font.render(
                "Press R to restart",
                True,
                (255, 255, 255)
            )

            screen.blit(
                restart_text,
                (
                    WIDTH // 2 - restart_text.get_width() // 2,
                    HEIGHT // 2 + game_over_text.get_height()
                )
            )


    # Pause message
    if paused:

        pause_text = font.render(
            "PAUSE",
            True,
            (255, 255, 255)
        )

        screen.blit(
            pause_text,
            (
                WIDTH // 2 - pause_text.get_width() // 2,
                HEIGHT // 2 - pause_text.get_height() // 2
            )
        )


    pygame.display.flip()


# Quit Pygame
pygame.quit()