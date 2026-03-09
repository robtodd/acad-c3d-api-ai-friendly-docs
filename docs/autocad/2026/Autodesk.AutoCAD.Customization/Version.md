### Description

A `VersionableElement` can be set to one of the release values in this enum with the exception of `Unknown`. When reading `CompatibleVersions`, if the value comes back as `Unknown`, it is assumed that the element is not compatible with the current release.

### Visual Basic

```
Public Enum Version
  CurrentVersion = &H15
  TwoThousandEight = 2
  TwoThousandEighteen = 12
  TwoThousandEleven = 5
  TwoThousandFifteen = 9
  TwoThousandFourteen = 8
  TwoThousandNine = 3
  TwoThousandNineteen = 13
  TwoThousandSeven = 1
  TwoThousandSeventeen = 11
  TwoThousandSix = 0
  TwoThousandSixteen = 10
  TwoThousandTen = 4
  TwoThousandThirteen = 7
  TwoThousandTwelve = 6
  TwoThousandTwenty = 14
  TwoThousandTwentyFive = &H13
  TwoThousandTwentyFour = &H12
  TwoThousandTwentyOne = 15
  TwoThousandTwentySix = 20
  TwoThousandTwentyThree = &H11
  TwoThousandTwentyTwo = &H10
  Unknown = &H16
End Enum
```

### Members

| Members | Description |
| --- | --- |
| CurrentVersion = 0x15 | The current release version. |
| TwoThousandEight = 2 | 2008 Version |
| TwoThousandEighteen = 12 | 2018 Version |
| TwoThousandEleven = 5 | 2011 Version |
| TwoThousandFifteen = 9 | 2015 Version |
| TwoThousandFourteen = 8 | 2014 Version |
| TwoThousandNine = 3 | 2009 Version |
| TwoThousandNineteen = 13 | 2019 Version |
| TwoThousandSeven = 1 | 2007 Version |
| TwoThousandSeventeen = 11 | 2017 Version |
| TwoThousandSix = 0 | 2006 Version |
| TwoThousandSixteen = 10 | 2016 Version |
| TwoThousandTen = 4 | 2010 Version |
| TwoThousandThirteen = 7 | 2013 Version |
| TwoThousandTwelve = 6 | 2012 Version |
| TwoThousandTwenty = 14 | 2020 Version |
| TwoThousandTwentyFive = 0x13 | 2025 version |
| TwoThousandTwentyFour = 0x12 | 2024 version |
| TwoThousandTwentyOne = 15 | 2021 Version |
| TwoThousandTwentySix = 20 | 2026 version |
| TwoThousandTwentyThree = 0x11 | 2023 Version |
| TwoThousandTwentyTwo = 0x10 | 2022 Version |
| Unknown = 0x16 | For internal use only. |

### Previous Declaration

```
public enum Version {
 CurrentVersion = 20,
 TwoThousandEight = 2,
 TwoThousandEighteen = 12,
 TwoThousandEleven = 5,
 TwoThousandFifteen = 9,
 TwoThousandFourteen = 8,
 TwoThousandNine = 3,
 TwoThousandNineteen = 13,
 TwoThousandSeven = 1,
 TwoThousandSeventeen = 11,
 TwoThousandSix = 0,
 TwoThousandSixteen = 10,
 TwoThousandTen = 4,
 TwoThousandThirteen = 7,
 TwoThousandTwelve = 6,
 TwoThousandTwenty = 14,
 TwoThousandTwentyFive = 0x13,
 TwoThousandTwentyFour = 0x12,
 TwoThousandTwentyOne = 15,
 TwoThousandTwentyThree = 0x11,
 TwoThousandTwentyTwo = 0x10,
 Unknown = 0x15
}
```
