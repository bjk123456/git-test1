from moviepy.editor import VideoFileClip


def parse_time(time_str):
    """
    将 '分:秒' 字符串转换为秒数（支持 '分:秒' 或 '秒' 格式）
    例如：'1:30' => 90, '45' => 45
    """
    parts = time_str.strip().split(":")
    if len(parts) == 1:
        return float(parts[0])
    elif len(parts) == 2:
        minutes = int(parts[0])
        seconds = float(parts[1])
        return minutes * 60 + seconds
    else:
        raise ValueError("时间格式错误，应为 '分:秒' 或 '秒'")


def cut_video_segment(input_path, output_path, start_time_str, end_time_str):
    """
    截取视频的某个时间段，并保存为新视频。

    参数:
    - input_path: 输入视频路径
    - output_path: 输出视频路径
    - start_time_str: 开始时间（格式："分:秒" 或 "秒"）
    - end_time_str: 结束时间（格式："分:秒" 或 "秒"）
    """
    try:
        start_time = parse_time(start_time_str)
        end_time = parse_time(end_time_str)

        print(f"加载视频：{input_path}")
        video = VideoFileClip(input_path)

        print(f"截取时间段：{start_time_str} 到 {end_time_str}（共 {end_time - start_time:.2f} 秒）")
        clip = video.subclip(start_time, end_time)

        print(f"保存新视频到：{output_path}")
        clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

        print("截取完成 ✅")

    except Exception as e:
        print("发生错误 ❌：", e)


# 示例调用
if __name__ == "__main__":
    input_video_path = "C:/Users/OMEN/Desktop/taiyuan2/2.avi"  # 替换为你的源视频路径
    output_video_path = "C:/Users/OMEN/Desktop/taiyuan2/cuttest.avi"  # 保存路径
    start_time_str = "1:10"  # 例如：1分10秒
    end_time_str = "2:00"  # 例如：2分0秒

    cut_video_segment(input_video_path, output_video_path, start_time_str, end_time_str)