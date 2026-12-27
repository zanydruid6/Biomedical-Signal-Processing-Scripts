% Design a bandpass filter
Fs = 1000; % Sampling frequency (Hz)
Fpass1 = 50; % Lower passband frequency (Hz)
Fpass2 = 150; % Upper passband frequency (Hz)
N = 100;   % Filter order
bandpass_filter = designfilt('bandpassfir', 'FilterOrder', N, 'CutoffFrequency1', Fpass1, 'CutoffFrequency2', Fpass2, 'SampleRate', Fs);

% Apply the filter to a signal (signal_data)
filtered_signal = filtfilt(bandpass_filter, signal_data);