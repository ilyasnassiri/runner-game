# Importation des modules nécessaires
import pygame  # Module principal pour le développement du jeu
from sys import exit  # Pour quitter proprement l'application
from random import randint, choice  # Pour générer des valeurs aléatoires

# Définition de la classe du joueur
class Player(pygame.sprite.Sprite): #Sprite est une class qui représente un ou des élément graphique et il facilite la gestion du collision
    def __init__(self):
        # Initialisation de la classe parente Sprite
        super().__init__()
        
        # Chargement des images pour l'animation de marche et sauter
        player_walk_1 = pygame.image.load('Graphic/Player/player_walk_1.png').convert_alpha()
        player_walk_2 = pygame.image.load('Images/player_walk_2.png').convert_alpha()
        self.player_jump = pygame.image.load('Images/jump.png').convert_alpha()
        
        # List d'annimation du joueur marche
        self.player_walk = [player_walk_1, player_walk_2]
        
        # Index pour l'animation
        self.player_index = 0
        self.image = self.player_walk[self.player_index]

        # Rectangle de collision initial
        self.rect = self.image.get_rect(midbottom=(80, 300))
        
        # Gravité appliquée au joueur
        self.gravity = 0

        # Chargement du son de saut
        self.jump_sound = pygame.mixer.Sound('audio/jump.mp3')
        self.jump_sound.set_volume(0.5)  # Réglage du volume

    def player_input(self):
        # Détection des touches pressées
        keys = pygame.key.get_pressed()
        
        # Saut si la barre espace est pressée et que le joueur est au sol
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300:
            self.gravity = -20  # Force du saut
            self.jump_sound.play()  # Joue le son de saut

    def apply_gravity(self):
        # Application de la gravité
        self.gravity += 1  # Augmente la gravité à chaque frame
        self.rect.y += self.gravity  # Applique la gravité
        
        # Empêche le joueur de passer sous le sol
        if self.rect.bottom >= 300:
            self.rect.bottom = 300

    def animation_state(self):
        # Gestion des animations
        if self.rect.bottom < 300:  # Si le joueur saute
            self.image = self.player_jump  # Utilise l'image de saut
        else:  # Si le joueur est au sol
            # Animation de marche
            self.player_index += 0.1  # Incrémente l'index d'animation
            if self.player_index >= len(self.player_walk):  # Boucle l'animation
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]  # Met à jour l'image

    def update(self):
        # Méthode appelée à chaque frame
        self.player_input()  # Gère les entrées
        self.apply_gravity()  # Applique la gravité
        self.animation_state()  # Gère l'animation

# Définition de la classe des obstacles
class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):
        # Initialisation de la classe parente Sprite
        super().__init__()
        
        # Chargement des images selon le type d'obstacle
        if type == 'fly':  # Si c'est une mouche
            fly_1 = pygame.image.load('Images/Fly1.png').convert_alpha()
            fly_2 = pygame.image.load('Images/Fly2.png').convert_alpha()
            self.frames = [fly_1, fly_2]  # Animation de la mouche
            y_pos = 210  # Position y dans le ciel
        else:  # Si c'est un escargot
            snail_1 = pygame.image.load('Images/snail1.png').convert_alpha()
            snail_2 = pygame.image.load('Images/snail2.png').convert_alpha()
            self.frames = [snail_1, snail_2]  # Animation de l'escargot
            y_pos = 300  # Position y au sol

        # Initialisation de l'animation
        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        
        # Positionnement aléatoire de l'obstacle
        self.rect = self.image.get_rect(midbottom=(randint(900, 1100), y_pos))

    def animation_state(self):
        # Gestion de l'animation de l'obstacle
        self.animation_index += 0.1  # Incrémente l'index
        if self.animation_index >= len(self.frames):  # Boucle l'animation
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]  # Met à jour l'image

    def update(self):
        # Méthode appelée à chaque frame
        self.animation_state()  # Anime l'obstacle
        self.rect.x -= 6  # Déplace l'obstacle vers la gauche
        self.destroy()  # Vérifie si l'obstacle doit être supprimé

    def destroy(self):
        # Supprime l'obstacle s'il sort de l'écran
        if self.rect.x <= -100:
            self.kill()

def display_score():
    # Calcule et affiche le score
    #pygame.time.get_ticks() il nous donnons la duree du temps depui on a execute le programme en ms
    current_time = int((pygame.time.get_ticks() / 1000)*3) - start_time  # Temps en secondes 
    score_surf = test_font.render(f'Score: {current_time}', False, (64, 64, 64))  # Crée le texte
    score_rect = score_surf.get_rect(center=(400, 50))  # Position du texte
    screen.blit(score_surf, score_rect)  # Affiche le texte
    return current_time  # Retourne le score actuel

def collision_sprite():
    # Détecte les collisions entre le joueur et les obstacles
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False):
        obstacle_group.empty()  # Supprime tous les obstacles
        return False  # Indique que le jeu est terminé
    else:
        return True  # Indique que le jeu continue


# Programme prinsipale

# Initialisation de Pygame
pygame.init()  # Initialise tous les modules pygame

# Configuration de la fenêtre
screen = pygame.display.set_mode((800, 400))  # Crée une fenêtre 800x400
pygame.display.set_caption('Runner')  # Donne un titre à la fenêtre

# Initialisation des variables
clock = pygame.time.Clock()  # Pour contrôler le taux de rafraîchissement
test_font = pygame.font.Font('Font/Pixeltype.ttf', 50)  # Charge la police
game_active = False  # État du jeu (menu/jeu actif)
start_time = 0  # Temps de début de partie
score = 0  # Score du joueur

# Création des groupes de sprites
player = pygame.sprite.GroupSingle()  # Groupe pour le joueur (un seul)
player.add(Player())  # Ajoute le joueur au groupe

obstacle_group = pygame.sprite.Group()  # Groupe pour les obstacles

# Chargement des images de fond
sky_surface = pygame.image.load('Images/Sky.png').convert()
ground_surface = pygame.image.load('Images/ground.png').convert()

# Écran de titre
player_stand = pygame.image.load('Images/player_stand.png').convert_alpha()
player_stand = pygame.transform.rotozoom(player_stand, 0, 2)  # Agrandit l'image
player_stand_rect = player_stand.get_rect(center=(400, 200))  # Position de l'image

# Textes pour l'écran de titre
game_name = test_font.render('Pixel Runner', False, (111, 196, 169))
game_name_rect = game_name.get_rect(center=(400, 80))

game_message = test_font.render('Press space to run', False, (111, 196, 169))
game_message_rect = game_message.get_rect(center=(400, 330))

# Configuration du timer pour les obstacles
obstacle_timer = pygame.USEREVENT + 1  # Crée un événement personnalisé pour éviter les conflits avec les événements système comme les clics ou les touches
pygame.time.set_timer(obstacle_timer, 1500)  # Déclenché toutes les 1.5 secondes

# Boucle principale du jeu
while True:
    # Gestion des événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Si l'utilisateur ferme la fenêtre
            pygame.quit()  # Quitte pygame
            exit()  # Quitte le programme

        if game_active:  # Si le jeu est en cours
            if event.type == obstacle_timer:  # Si l'événement timer est déclenché
                # Ajoute un nouvel obstacle (75% escargot, 25% mouche)
                obstacle_group.add(Obstacle(choice(['fly', 'snail', 'snail', 'snail'])))
        else:  # Si on est dans le menu
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:  # Si espace est pressé
                game_active = True  # Lance le jeu
                start_time = int((pygame.time.get_ticks() / 1000)*3)  # Enregistre le temps de début

    if game_active:  # Si le jeu est en cours
        # Affichage du fond
        screen.blit(sky_surface, (0, 0))  # Ciel
        screen.blit(ground_surface, (0, 300))  # Sol
        
        # Affichage et mise à jour du score
        score = display_score()
        
        # Affichage et mise à jour du joueur
        player.draw(screen)  # Dessine le joueur
        player.update()  # Met à jour le joueur

        # Affichage et mise à jour des obstacles
        obstacle_group.draw(screen)  # Dessine les obstacles
        obstacle_group.update()  # Met à jour les obstacles

        # Vérification des collisions
        game_active = collision_sprite()
    else:  # Si on est dans le menu
        # Affichage de l'écran de menu
        screen.fill((94, 129, 162))  # Fond bleu
        screen.blit(player_stand, player_stand_rect)  # Image du joueur
        
        # Préparation du message de score
        score_message = test_font.render(f'Your score: {score}', False, (111, 196, 169))
        score_message_rect = score_message.get_rect(center=(400, 330))
        
        # Affichage du titre
        screen.blit(game_name, game_name_rect)
        
        # Affichage du message approprié
        if score == 0:  # Si aucun score enregistré
            screen.blit(game_message, game_message_rect)  # Message d'instructions
        else:  # Si un score existe
            screen.blit(score_message, score_message_rect)  # Affiche le score

    # Mise à jour de l'affichage
    pygame.display.update()  # Actualise l'écran
    
    # Contrôle du taux de rafraîchissement
    clock.tick(60)  # 60 images par seconde