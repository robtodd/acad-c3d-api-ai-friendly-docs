Base class for all Civil exceptions.

## Inheritance Hierarchy

SystemObject\
  SystemException\
    Autodesk.CivilCivilException\
      [Autodesk.CivilEntityNotFoundException](EntityNotFoundException.md)\
      [Autodesk.CivilPointNotOnEntityException](PointNotOnEntityException.md)\
      [Autodesk.CivilSurfaceException](SurfaceException.md)\
      [Autodesk.CivilSurveyException](SurveyException.md)\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
[SerializableAttribute]
public class CivilException : Exception
```

#### VB

```
<SerializableAttribute>
Public Class CivilException
	Inherits Exception
```

#### C++

```
[SerializableAttribute]
public ref class CivilException : public Exception
```

The CivilException type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [CivilException](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/789a0151-a6e7-927e-36aa-adaacd197d8f.htm) | Constructor. |
|  | [CivilException(ErrorStatus)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/46fe77f1-82f2-45cd-4ca1-637b5ac61e2c.htm) | Constructor. |
|  | [CivilException(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a0ab8ff3-fe83-fa1f-d29d-fd1f9666d1dc.htm) | Constructor. |
|  | [CivilException(ErrorStatus, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/24d40327-1e09-cd49-4189-31c7208fbd56.htm) | Constructor. |
|  | [CivilException(String, Exception)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10a9556d-f44c-eaa5-1f14-0e5e4749c9d6.htm) | Constructor. |
|  | [CivilException(ErrorStatus, String, Exception)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8f70705a-eeee-98c2-d173-c6a39045460d.htm) | Constructor. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ErrorHandler](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/25fbf803-751e-655f-9a8a-e94693530024.htm) | Throws an ErrorStatus.UnknownError. |
|  | [ErrorHandler(ErrorStatus)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d43febda-4eeb-0299-0d36-b5f606858f75.htm) | Throws an ErrorStatus.UnknownError. |
|  | [ErrorHandler(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ec1844be-9c7f-6ed9-b3ea-087637428ec7.htm) | Throws an ErrorStatus.UnknownError. |
|  | [ErrorHandler(ErrorStatus, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/46f37886-a870-caff-5c2b-33099ba53c6d.htm) | Throws an ErrorStatus.UnknownError. |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
