The master label style class, containing feature-specific label styles and associated information such as derived styles.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesLabelStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class LabelStyle : StyleBase
```

#### VB

```
Public NotInheritable Class LabelStyle
	Inherits StyleBase
```

#### C++

```
public ref class LabelStyle sealed : public StyleBase
```

The LabelStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ChildrenCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15c9899d-f171-267f-82d1-16c6f31aacf4.htm) | Gets the number of child label style under the current labelstyle node. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1557491e-5434-3e25-62f5-b8c0fbf1b3d0.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c6be1be-9d95-6abc-001f-3e8aa4800227.htm) |  |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [ParentLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80b697c4-9754-c4f0-69cb-e3b8b31dce11.htm) | Gets the object id of parent lable style . |
|  | [Properties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19e7987e-185e-e788-2f09-270baa467d42.htm) | Gets the leader related properties of the default label style settings. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddChild](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00491906-f4ca-00da-64cc-9dcbf47de892.htm) | Add a new child label style to the current label style's node with the default setings' value. |
|  | [AddComponent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f93122f-b265-a554-dc63-951502cdf101.htm) | Add a valid component into the label style. |
|  | [AddReferenceTextComponent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/554dbeaa-77bf-91cf-66bf-e1d8e19057e3.htm) | Add ReferenceText component into the label style. |
|  | [AddTextForEachComponent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6205f217-6c2c-b9e1-d0b2-ee44d7c49d96.htm) | Add TextForEach component into the label style. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetComponents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b45a9b62-704a-1f0e-29e6-c2adb3d46723.htm) | Gets the objectId collection of label style components that specify the appearance and behavior of labels. |
|  | [GetComponentsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ffdd8779-c377-8d9c-9056-054fb4d25a3b.htm) | The number of all components. |
|  | [GetComponentsCount(LabelStyleComponentType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2ffc9d9-3bce-ad33-0213-18cf64dd8e51.htm) | The number of a specific type of component. |
|  | [GetComponentsDrawOrder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c066e226-a4fd-20e3-e525-bc526fe710f2.htm) | Gets the supported components in draw order, component at the end(as UI list on the top) is drawn last. |
|  | [GetDescendantIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6039961-e4e1-dea9-528d-a99cb42d0163.htm) | Gets the objectId collection of all descendant label style objects. |
|  | [IsSupportedComponent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae9c360b-02ae-3915-ddb9-bc8514c445a4.htm) | Gets an bool value specifies whether the component type is supported in this label style. |
|  | [RemoveAllDescendants](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da20a8a5-3b2c-e1ae-c13a-655abd1a1c5c.htm) | Removes all the descendants under the current labelstyle node. |
|  | [RemoveChild(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e13325a-a313-e79c-1fc9-a6beee2d86c4.htm) | Removes a child label style by index from the current labelstyle node. |
|  | [RemoveChild(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/165014e1-9bef-c8e2-947c-f58c5ed6649f.htm) | Removes a child label style by name from the current labelstyle node. |
|  | [RemoveComponent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68561626-f4de-4173-f67a-ec60500faf02.htm) | Remove a component from the label style. |
|  | [SetComponentsDrawOrder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d42b5fed-cc09-f521-4fe5-7959fd31e785.htm) | Sets the supported components' draw order. |
|  | [SwitchComponentsDrawOrder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7b17cd5-edc7-9386-0e1d-5c0e400b28a5.htm) | Switch the supported components' draw order by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
