This class encapsulates a triangle edge in a TinSurface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesTinSurfaceObject](TinSurfaceObject.md)\
    Autodesk.Civil.DatabaseServicesTinSurfaceEdge\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class TinSurfaceEdge : TinSurfaceObject
```

#### VB

```
Public NotInheritable Class TinSurfaceEdge
	Inherits TinSurfaceObject
```

#### C++

```
public ref class TinSurfaceEdge sealed : public TinSurfaceObject
```

The TinSurfaceEdge type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsLocked](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/85c25a54-b73e-4fcc-4a7f-63555fbb7bbb.htm) | Gets a boolean value that specifies whether the edge is locked. |
|  | [IsValid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c7366f3b-b6d7-1d61-9a91-0dd2a7d6adca.htm) | Gets whether the TinSurfaceEdge object is valid.  (Overrides [TinSurfaceObjectIsValid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1ce3738b-c8b4-05c6-5c72-56563f6b13f1.htm)) |
|  | [Surface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3108a204-8423-9bd1-3148-bb1962d15554.htm) | Gets the parent Surface to which the object belongs.  (Inherited from [TinSurfaceObject](TinSurfaceObject.md)) |
|  | [Triangle1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/86b2347d-23a0-055d-8474-babaa7d36ea5.htm) | Gets one of the triangles that the edge belongs to. |
|  | [Triangle2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a5c37a74-8feb-f9a5-ffb7-4a29e1432600.htm) | Gets the second triangles that the edge belongs to, if it belongs to two triangles. |
|  | [Vertex1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f7662237-1bc8-6773-0a1e-8548b37faef5.htm) | Gets one end vertex for the edge. |
|  | [Vertex2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4160539f-f159-f5d4-dcfb-f34f04ce80b7.htm) | Gets the other end vertex for the edge. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a8009f8-6def-99ba-68b2-f53c9b727d36.htm) | (Inherited from [TinSurfaceObject](TinSurfaceObject.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fb3a96e9-8fce-101a-34f5-84d5305aff4b.htm) | (Overrides [TinSurfaceObjectEquals(Object)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c2daac36-0c54-9292-0919-b8e217730737.htm)) |
|  | [GetHashCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fded3768-8977-e15d-ad61-eac315f9dd10.htm) | (Overrides [TinSurfaceObjectGetHashCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a16ba36-5865-02c0-2638-59682507d96b.htm)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
