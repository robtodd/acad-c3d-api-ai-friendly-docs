Represents an SectionPoint object. An SectionPoint is a geometry point of a section.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]\
    Autodesk.Civil.DatabaseServicesSectionPoint\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SectionPoint : [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]
```

#### VB

```
Public Class SectionPoint
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]
```

#### C++

```
public ref class SectionPoint : public [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]
```

The SectionPoint type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Location](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/65afc726-1519-0204-b0f9-0d5e99201fd5.htm) | Gets the location of the geometry point. |
|  | [SegmentTo](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/80227c95-90a5-f9da-7c6c-a1ffdc500836.htm) | Returns the index of the other section point that creates a line segment with this section point. If no segment can be drawn from this point, then -1 is returned. This can happen if there is no underlying surface to determine elevation, such as a hole in a tin/dtm surface, or if the terrain is narrower than the section or the sample line, such that it's not possible to compute all elevations of the section point elevations. For valid segments, only consider segments from this point to other points of index >= 0 |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
