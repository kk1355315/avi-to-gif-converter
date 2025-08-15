import os
from moviepy.video.io.VideoFileClip import VideoFileClip
from moviepy.video.fx.MultiplySpeed import MultiplySpeed

def convert_avi_to_gif(input_folder="."):
    """
    Converts all AVI files in a folder to compressed, sped-up GIFs.

    Each GIF will have a duration of 2 seconds or less.
    """
    files = os.listdir(input_folder)
    avi_files = [f for f in files if f.lower().endswith(".avi")]

    if not avi_files:
        print("No .avi files found in the current directory.")
        return

    for avi_file in avi_files:
        input_path = os.path.join(input_folder, avi_file)
        
        # 使用更清晰的方式修正错误
        base_filename, _ = os.path.splitext(avi_file)
        output_filename = base_filename + ".gif"
        output_path = os.path.join(input_folder, output_filename)

        try:
            print(f"Processing {avi_file}...")
            clip = VideoFileClip(input_path)

            # Calculate speedup factor
            duration = clip.duration
            speedup_factor = 1
            if duration > 2:
                speedup_factor = duration / 2.0

            # Apply speedup and resize for compression
            final_clip = MultiplySpeed(factor=speedup_factor).apply(clip).resized(width=480) # resize to 480p width for smaller file size

            # Write to GIF
            final_clip.write_gif(output_path, fps=15)

            print(f"Successfully converted {avi_file} to {output_filename}")
            clip.close()
            final_clip.close()

        except Exception as e:
            print(f"Error processing {avi_file}: {e}")

if __name__ == "__main__":
    convert_avi_to_gif()