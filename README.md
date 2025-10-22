# A sample python file to read data copied from my google calendar to track my swims over the year


1. Do a search for "swim:" in google calendar
2. Copy and paste the resulting output into a file.  Then remove the gubbins from the top.  This will look like this:
3. Pattern to match is 
(\d+\s\w{3,4}\s\d{4}).*\w{3}\s.*\nSwim:(\s)*(\d+)[\s]*lengths.*
4. Make sure there is a newline at the bottom otherwise the last group doesn't get matched for some reason that I can't be bothered to work out why

```
22
Jul 2017, Sat
All day
Swim. 56x25m.

25
Jul 2017, Tue
All day
Swim. 50x25m.

5
Aug 2017, Sat
All day
Swim. 42 or 44 x 25m.

9
Aug 2017, Wed
All day
Swim. 46x25m.
```

etc etc...
