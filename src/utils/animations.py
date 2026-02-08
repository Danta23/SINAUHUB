"""
Animation Utilities Module
Provides smooth Tween animations for UI components
"""

from PyQt5.QtCore import QPropertyAnimation, QEasingCurve, QRect, QSize, Qt
from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QColor


class AnimationManager:
    """Manages smooth animations for UI elements"""
    
    # Animation durations (in milliseconds)
    DURATION_FAST = 200
    DURATION_NORMAL = 300
    DURATION_SLOW = 500
    
    # Easing curves for different animation types
    EASING_IN_OUT_CUBIC = QEasingCurve.InOutCubic
    EASING_OUT_CUBIC = QEasingCurve.OutCubic
    EASING_IN_CUBIC = QEasingCurve.InCubic
    EASING_OUT_QUART = QEasingCurve.OutQuart
    EASING_IN_OUT_QUART = QEasingCurve.InOutQuart
    
    @staticmethod
    def fade_in(widget: QWidget, duration: int = DURATION_NORMAL,
                easing=EASING_OUT_CUBIC) -> QPropertyAnimation:
        """Fade in animation"""
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setStartValue(0.0)
        animation.setEndValue(1.0)
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation
    
    @staticmethod
    def fade_out(widget: QWidget, duration: int = DURATION_NORMAL,
                 easing=EASING_IN_CUBIC) -> QPropertyAnimation:
        """Fade out animation"""
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setStartValue(1.0)
        animation.setEndValue(0.0)
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation
    
    @staticmethod
    def slide_from_top(widget: QWidget, start_y: int, end_y: int,
                       duration: int = DURATION_NORMAL,
                       easing=EASING_OUT_CUBIC) -> QPropertyAnimation:
        """Slide from top animation"""
        animation = QPropertyAnimation(widget, b"geometry")
        
        current_geom = widget.geometry()
        animation.setStartValue(QRect(current_geom.x(), start_y, 
                                      current_geom.width(), current_geom.height()))
        animation.setEndValue(QRect(current_geom.x(), end_y,
                                    current_geom.width(), current_geom.height()))
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation
    
    @staticmethod
    def slide_from_left(widget: QWidget, start_x: int, end_x: int,
                        duration: int = DURATION_NORMAL,
                        easing=EASING_OUT_CUBIC) -> QPropertyAnimation:
        """Slide from left animation"""
        animation = QPropertyAnimation(widget, b"geometry")
        
        current_geom = widget.geometry()
        animation.setStartValue(QRect(start_x, current_geom.y(),
                                      current_geom.width(), current_geom.height()))
        animation.setEndValue(QRect(end_x, current_geom.y(),
                                    current_geom.width(), current_geom.height()))
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation
    
    @staticmethod
    def expand_height(widget: QWidget, start_height: int, end_height: int,
                      duration: int = DURATION_NORMAL,
                      easing=EASING_OUT_CUBIC) -> QPropertyAnimation:
        """Expand/collapse height animation"""
        animation = QPropertyAnimation(widget, b"geometry")
        
        current_geom = widget.geometry()
        animation.setStartValue(QRect(current_geom.x(), current_geom.y(),
                                      current_geom.width(), start_height))
        animation.setEndValue(QRect(current_geom.x(), current_geom.y(),
                                    current_geom.width(), end_height))
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation
    
    @staticmethod
    def scale_animation(widget: QWidget, duration: int = DURATION_FAST,
                        easing=EASING_OUT_QUART) -> QPropertyAnimation:
        """Smooth scale animation for button press"""
        animation = QPropertyAnimation(widget, b"geometry")
        
        current_geom = widget.geometry()
        width = current_geom.width()
        height = current_geom.height()
        
        # Slightly shrink on animation
        animation.setStartValue(current_geom)
        animation.setEndValue(QRect(current_geom.x() + 2, current_geom.y() + 2,
                                    width - 4, height - 4))
        animation.setDuration(duration)
        animation.setEasingCurve(easing)
        return animation


class TransitionHelper:
    """Helper for managing transitions between screens"""
    
    @staticmethod
    def cross_fade_transition(widget_from: QWidget, widget_to: QWidget,
                              duration: int = AnimationManager.DURATION_NORMAL):
        """Cross fade transition between two widgets"""
        fade_out = AnimationManager.fade_out(widget_from, duration)
        fade_in = AnimationManager.fade_in(widget_to, duration)
        
        return fade_out, fade_in


class ButtonAnimationHelper:
    """Helper for button animations"""
    
    @staticmethod
    def hover_glow(button):
        """Add glow effect on hover (via stylesheet)"""
        button.setStyleSheet(f"""
            QPushButton {{
                background-color: #0078d4;
                color: #ffffff;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-weight: bold;
                transition: all 200ms cubic-bezier(0.4, 0, 0.2, 1);
            }}
            
            QPushButton:hover {{
                background-color: #106ebe;
            }}
            
            QPushButton:pressed {{
                background-color: #005a9e;
            }}
        """)
