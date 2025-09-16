"""
CSS220 Programming Assignment: Rock, Paper, Scissors Game
With Pygame Visuals
Author: Huzaifa Quaid
Date: September 04, 2025
Description: A full visual game using Pygame
"""

import pygame
import sys
import random
import os

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock Paper Scissors - Video Game Edition")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
YELLOW = (255, 255, 0)
PURPLE = (180, 70, 255)

# Load assets
def load_image(name, size):
    """Load and scale an image"""
    try:
        image = pygame.image.load(f"assets/{name}.png")
        return pygame.transform.scale(image, size)
    except:
        # Fallback rectangle if image not found
        surf = pygame.Surface(size)
        surf.fill(PURPLE)
        return surf

# Load images
rock_img = load_image("rock", (150, 150))
paper_img = load_image("paper", (150, 150))
scissors_img = load_image("scissors", (150, 150))
background_img = load_image("background", (WIDTH, HEIGHT))

# Fonts
title_font = pygame.font.SysFont("arial", 48, bold=True)
normal_font = pygame.font.SysFont("arial", 32)
score_font = pygame.font.SysFont("arial", 28)

# Game variables
user_wins = 0
computer_wins = 0
ties = 0
user_choices = {'rock': 0, 'paper': 0, 'scissors': 0}
current_round = 0
game_state = "menu"  # menu, playing, result, game_over
user_choice = None
computer_choice = None
result = None

# Button class
class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        
    def draw(self, surface):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=15)
        pygame.draw.rect(surface, BLACK, self.rect, 3, border_radius=15)
        
        text_surf = normal_font.render(self.text, True, BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered
        
    def is_clicked(self, pos, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(pos)
        return False

# Create buttons
rock_btn = Button(150, 400, 120, 50, "ROCK", BLUE, (100, 180, 255))
paper_btn = Button(340, 400, 120, 50, "PAPER", GREEN, (100, 255, 100))
scissors_btn = Button(530, 400, 120, 50, "SCISSORS", RED, (255, 100, 100))
play_again_btn = Button(300, 500, 200, 50, "PLAY AGAIN", YELLOW, (255, 255, 150))
quit_btn = Button(650, 550, 120, 40, "QUIT", RED, (255, 100, 100))

def get_computer_choice():
    """Determine computer's choice based on user's history"""
    total = sum(user_choices.values())
    if total == 0:
        return random.choice(['rock', 'paper', 'scissors'])
    
    # Find user's most frequent choice
    max_count = max(user_choices.values())
    most_frequent = [weapon for weapon, count in user_choices.items() 
                    if count == max_count]
    
    if len(most_frequent) > 1:
        return random.choice(['rock', 'paper', 'scissors'])
    
    # Choose counter weapon
    user_preferred = most_frequent[0]
    if user_preferred == 'rock':
        return 'paper'
    elif user_preferred == 'paper':
        return 'scissors'
    else:
        return 'rock'

def determine_winner(user, computer):
    """Determine the winner of the round"""
    if user == computer:
        return 'tie'
    
    winning_combinations = {
        'rock': 'scissors',
        'paper': 'rock', 
        'scissors': 'paper'
    }
    
    return 'user' if winning_combinations[user] == computer else 'computer'

def draw_menu():
    """Draw the main menu screen"""
    screen.blit(background_img, (0, 0))
    
    # Title
    title = title_font.render("ROCK PAPER SCISSORS", True, BLUE)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
    
    # Instructions
    instr = normal_font.render("Choose your weapon!", True, WHITE)
    screen.blit(instr, (WIDTH//2 - instr.get_width()//2, 180))
    
    # Draw weapon buttons
    rock_btn.draw(screen)
    paper_btn.draw(screen)
    scissors_btn.draw(screen)
    
    # Draw weapon images above buttons
    screen.blit(rock_img, (150, 250))
    screen.blit(paper_img, (340, 250))
    screen.blit(scissors_img, (530, 250))
    
    # Draw score
    score_text = score_font.render(f"Score: You {user_wins} - {computer_wins} Computer | Ties: {ties}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 30))

def draw_result():
    """Draw the result screen"""
    screen.blit(background_img, (0, 0))
    
    # Show choices
    screen.blit(rock_img if user_choice == 'rock' else paper_img if user_choice == 'paper' else scissors_img, (200, 200))
    screen.blit(rock_img if computer_choice == 'rock' else paper_img if computer_choice == 'paper' else scissors_img, (450, 200))
    
    # Labels
    user_label = normal_font.render("YOUR CHOICE", True, GREEN)
    comp_label = normal_font.render("COMPUTER'S CHOICE", True, RED)
    screen.blit(user_label, (200, 370))
    screen.blit(comp_label, (450, 370))
    
    # Result text
    if result == 'user':
        result_text = title_font.render("YOU WIN!", True, GREEN)
    elif result == 'computer':
        result_text = title_font.render("COMPUTER WINS!", True, RED)
    else:
        result_text = title_font.render("IT'S A TIE!", True, YELLOW)
    
    screen.blit(result_text, (WIDTH//2 - result_text.get_width()//2, 100))
    
    # Play again button
    play_again_btn.draw(screen)
    
    # Score
    score_text = score_font.render(f"Score: You {user_wins} - {computer_wins} Computer | Ties: {ties}", True, WHITE)
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 30))

def draw_game_over():
    """Draw the game over screen"""
    screen.blit(background_img, (0, 0))
    
    # Final result
    if user_wins > computer_wins:
        result_text = title_font.render("YOU ARE THE CHAMPION!", True, GREEN)
    elif computer_wins > user_wins:
        result_text = title_font.render("COMPUTER WINS THE GAME!", True, RED)
    else:
        result_text = title_font.render("IT'S A TIE GAME!", True, YELLOW)
    
    screen.blit(result_text, (WIDTH//2 - result_text.get_width()//2, 100))
    
    # Statistics
    stats = [
        f"Your wins: {user_wins}",
        f"Computer wins: {computer_wins}",
        f"Ties: {ties}",
        f"Rocks chosen: {user_choices['rock']}",
        f"Papers chosen: {user_choices['paper']}",
        f"Scissors chosen: {user_choices['scissors']}"
    ]
    
    for i, stat in enumerate(stats):
        text = normal_font.render(stat, True, WHITE)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, 180 + i * 40))
    
    # Quit button
    quit_btn.draw(screen)

# Main game loop
clock = pygame.time.Clock()
running = True

while running:
    mouse_pos = pygame.mouse.get_pos()
    
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if game_state == "menu":
            rock_btn.check_hover(mouse_pos)
            paper_btn.check_hover(mouse_pos)
            scissors_btn.check_hover(mouse_pos)
            
            if rock_btn.is_clicked(mouse_pos, event):
                user_choice = 'rock'
                user_choices['rock'] += 1
                computer_choice = get_computer_choice()
                result = determine_winner(user_choice, computer_choice)
                
                if result == 'user':
                    user_wins += 1
                elif result == 'computer':
                    computer_wins += 1
                else:
                    ties += 1
                    
                game_state = "result"
                
            elif paper_btn.is_clicked(mouse_pos, event):
                user_choice = 'paper'
                user_choices['paper'] += 1
                computer_choice = get_computer_choice()
                result = determine_winner(user_choice, computer_choice)
                
                if result == 'user':
                    user_wins += 1
                elif result == 'computer':
                    computer_wins += 1
                else:
                    ties += 1
                    
                game_state = "result"
                
            elif scissors_btn.is_clicked(mouse_pos, event):
                user_choice = 'scissors'
                user_choices['scissors'] += 1
                computer_choice = get_computer_choice()
                result = determine_winner(user_choice, computer_choice)
                
                if result == 'user':
                    user_wins += 1
                elif result == 'computer':
                    computer_wins += 1
                else:
                    ties += 1
                    
                game_state = "result"
                
        elif game_state == "result":
            play_again_btn.check_hover(mouse_pos)
            
            if play_again_btn.is_clicked(mouse_pos, event):
                game_state = "menu"
                
        elif game_state == "game_over":
            quit_btn.check_hover(mouse_pos)
            
            if quit_btn.is_clicked(mouse_pos, event):
                running = False
    
    # Drawing
    if game_state == "menu":
        draw_menu()
    elif game_state == "result":
        draw_result()
    elif game_state == "game_over":
        draw_game_over()
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()