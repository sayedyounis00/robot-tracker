import cv2                # OpenCV library: Used for capturing video from the webcam, image processing, and drawing UI elements on the screen.
import mediapipe as mp    # MediaPipe library: Used for its pre-trained AI models to detect hands and extract 3D joint landmarks.
import math               # Python built-in math module: Used to calculate the angle of the hand to determine direction using atan2.

# ==========================================
# MODEL
# ==========================================
class HandDirectionModel:
    """
    The Model handles the core AI logic (MediaPipe detection) 
    and calculation of the hand direction. It holds no UI code.
    """
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7,
            max_num_hands=1
        )

    def _get_direction(self, p1, p2):
        """
        Calculates direction based on 2 points.
        p1: base (e.g., wrist)
        p2: tip (e.g., middle finger MCP)
        """
        dx = p2.x - p1.x
        # Invert dy because y grows downwards in image coordinates (0,0 is top-left)
        dy = p1.y - p2.y 
        
        angle = math.degrees(math.atan2(dy, dx))
        
        if -45 <= angle <= 45:
            return "Right"
        elif 45 < angle <= 135:
            return "Up"
        elif -135 <= angle < -45:
            return "Down"
        else:
            return "Left"

    def process_frame(self, image_rgb):
        """
        Processes an RGB image and returns the direction and landmarks.
        """
        results = self.hands.process(image_rgb)
        direction = "No hand detected"
        landmarks = None
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                landmarks = hand_landmarks
                
                # Use Wrist (0) and Middle Finger MCP (9) to determine the overall hand direction
                wrist = hand_landmarks.landmark[self.mp_hands.HandLandmark.WRIST]
                middle_mcp = hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
                
                direction = self._get_direction(wrist, middle_mcp)
                break # Process only the first hand detected
                
        return direction, landmarks, self.mp_hands.HAND_CONNECTIONS

    def release(self):
        self.hands.close()


# ==========================================
# VIEWMODEL
# ==========================================
class HandDirectionViewModel:
    """
    The ViewModel acts as the bridge. It takes raw camera frames,
    prepares them for the Model, calls the Model, and formats the 
    result for the View.
    """
    def __init__(self):
        self.model = HandDirectionModel()
        
    def process_camera_frame(self, image_bgr):
        # Convert BGR (OpenCV format) to RGB (MediaPipe format)
        image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
        
        # Ask Model to process it
        direction, landmarks, connections = self.model.process_frame(image_rgb)
        
        return direction, landmarks, connections

    def cleanup(self):
        self.model.release()


# ==========================================
# VIEW
# ==========================================
class HandDirectionView:
    """
    The View handles the UI (camera capture, displaying text, drawing).
    It asks the ViewModel for data.
    """
    def __init__(self):
        self.view_model = HandDirectionViewModel()
        self.cap = cv2.VideoCapture(0)
        self.mp_drawing = mp.solutions.drawing_utils
        
    def run(self):
        print("Starting camera... Press ESC to exit.")
        while self.cap.isOpened():
            success, image = self.cap.read()
            if not success:
                print("Failed to read from camera.")
                continue

            # Flip the image horizontally for a mirror effect
            image = cv2.flip(image, 1)
            
            # Pass the raw image to ViewModel to get processed data
            direction, landmarks, connections = self.view_model.process_camera_frame(image)
            
            # Update View: Draw landmarks if found
            if landmarks:
                self.mp_drawing.draw_landmarks(image, landmarks, connections)
                    
            # Update View: Display the direction text
            cv2.putText(image, f'Direction: {direction}', (10, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

            # Show the final image
            cv2.imshow('Hand Direction Tracker (MVVM)', image)
            
            # Exit loop when 'ESC' is pressed
            if cv2.waitKey(5) & 0xFF == 27:
                break
                
        self._cleanup()

    def _cleanup(self):
        self.cap.release()
        cv2.destroyAllWindows()
        self.view_model.cleanup()

# ==========================================
# MAIN ENTRY
# ==========================================
if __name__ == "__main__":
    app = HandDirectionView()
    app.run()
