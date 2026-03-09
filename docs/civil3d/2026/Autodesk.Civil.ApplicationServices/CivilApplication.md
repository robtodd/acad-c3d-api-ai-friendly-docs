The CivilApplication class. This is the base class used to access CivilDocument.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.ApplicationServicesCivilApplication\
\
\
**Namespace:** [Autodesk.Civil.ApplicationServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CivilApplication
```

#### VB

```
Public NotInheritable Class CivilApplication
```

#### C++

```
public ref class CivilApplication sealed
```

The CivilApplication type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ActiveDocument](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1275b124-60de-f957-fd8c-479eed3c6b00.htm) | Gets the active CivilDocument object. |
|  | [ActiveProduct](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a7dc73a-830c-7394-1197-ae37810291bf.htm) | Gets the type of the currently running product. For example, Civil 3D can also be run as AutoCAD. |
|  | [SurveyProjects](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fab359b4-3dfa-1648-8875-f1b6f9a75108.htm) | Gets the survey projects list information |

## Remarks

Use the CivilApplication object to get the current document, or to determine what application version is running.

## Example

####

```
1!ERROR: See log file!
```

## See Also

#### Reference

[Autodesk.Civil.ApplicationServices Namespace](_index.md)
