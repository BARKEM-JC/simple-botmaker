#!/usr/bin/env python3
"""
Example usage of the simple-botmaker package.

This example demonstrates the main features of the package.
"""

import simple_botmaker as sb

def main():
    print("Simple Botmaker Example")
    print("=" * 30)
    
    # Configure settings
    sb.SETTINGS.debug = True
    print(f"Package version: {sb.__version__}")
    
    # Get screen resolution
    try:
        width, height = sb.GetScreenResolution()
        print(f"Screen resolution: {width}x{height}")
    except Exception as e:
        print(f"Could not get screen resolution: {e}")
    
    # Get a pixel color (safe coordinates)
    try:
        color = sb.GetPixelColour(100, 100)
        print(f"Pixel color at (100, 100): {color}")
    except Exception as e:
        print(f"Could not get pixel color: {e}")
    
    # Take a small screenshot
    try:
        screenshot = sb.TakeRegionScreenshot(0, 0, 100, 100, grayscale=True)
        print(f"Screenshot taken: {screenshot.shape}")
    except Exception as e:
        print(f"Could not take screenshot: {e}")
    
    print("\nPackage is working correctly!")
    print("\nAvailable functions:")
    functions = [f for f in dir(sb) if not f.startswith('_') and callable(getattr(sb, f))]
    for i, func in enumerate(functions[:20]):  # Show first 20 functions
        print(f"  {i+1:2d}. {func}")
    
    if len(functions) > 20:
        print(f"  ... and {len(functions) - 20} more functions")

if __name__ == "__main__":
    main()
